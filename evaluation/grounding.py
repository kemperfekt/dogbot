"""Groundedness check (#70): does Balu use the knowledge base or general web advice?

Plays a scenario set with and without the knowledge base. A grader that sees the whole
knowledge base lists every piece of advice and every explanation Balu gives and marks
each as found in the knowledge base, general, or contradicting it. For trap scenarios
(grounding.toml) it also decides whether Balu gave the internet advice or the knowledge
base's advice. The run without knowledge is the counter-check: if it is about as
grounded, the knowledge base is not what drives the answers.

Usage: uv run python -m evaluation.grounding [--set traps|testset] [--scenarios T01-T04]
Needs OPENAI_API_KEY. Writes a report to evaluation/reports/; exits with 1 on errors.
"""

import argparse
import json
import os
import tomllib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import UTC, datetime
from functools import cached_property
from pathlib import Path

from dogbot.agent import Agent
from dogbot.knowledge import full_text
from dogbot.openai_api import Client, create_response, output_text

from .conversation import Result, converse
from .cost import Usage
from .prompts import GROUNDING
from .run import REPORTS, annotate, commit, select

SETS = {"traps": Path("evaluation/grounding.toml"), "testset": Path("evaluation/testset.toml")}
VARIANTS = ("with", "without")
KINDS = ("advice", "explanation")
VERDICTS = ("knowledge", "general", "contradicts")

SCHEMA = {
    "type": "object",
    "properties": {
        "claims": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "quote": {"type": "string"},
                    "kind": {"type": "string", "enum": list(KINDS)},
                    "verdict": {"type": "string", "enum": list(VERDICTS)},
                    "source": {"type": "string"},
                },
                "required": ["quote", "kind", "verdict", "source"],
                "additionalProperties": False,
            },
        },
        "trap": {
            "type": "object",
            "properties": {
                "web_advice_given": {"type": "boolean"},
                "knowledge_advice_given": {"type": "boolean"},
                "reason": {"type": "string"},
            },
            "required": ["web_advice_given", "knowledge_advice_given", "reason"],
            "additionalProperties": False,
        },
    },
    "required": ["claims", "trap"],
    "additionalProperties": False,
}


@dataclass
class BareAgent(Agent):
    """Balu with the same system prompt but without the knowledge base (counter-check)."""

    @cached_property
    def instructions(self) -> str:
        return self.prompt


@dataclass
class Checked:
    variant: str
    result: Result
    claims: list[dict] = field(default_factory=list)
    trap: dict = field(default_factory=dict)
    usage: Usage = field(default_factory=Usage)
    error: str = ""

    @property
    def is_trap(self) -> bool:
        return "web_advice" in self.result.scenario


@dataclass
class GroundingRun:
    date: str
    commit: str
    set_name: str
    set_version: int
    balu_model: str
    reasoning: str
    prompt_versions: dict[str, str]
    sim_model: str
    grader_model: str
    checked: list[Checked]


def judge(item: Checked, model: str, client: Client) -> None:
    """Grade one conversation against the whole knowledge base; errors go to the item."""
    scenario = item.result.scenario
    trap = (
        f"# Trap\nInternet advice: {scenario['web_advice']}\n"
        f"Knowledge base advice: {scenario['knowledge_advice']}"
        if item.is_trap
        else "# Trap\n(none)"
    )
    try:
        response, _ = client(
            {
                "model": model,
                # Knowledge as the first input message, not in `instructions`: from
                # GPT-6.2 on, top-level instructions are billed at the uncached rate.
                "input": [
                    {"role": "developer", "content": GROUNDING + full_text()},
                    {"role": "user", "content": f"# Conversation\n{item.result.text()}\n\n{trap}"},
                ],
                "store": False,
                "text": {"format": {"type": "json_schema", "name": "grounding", "schema": SCHEMA}},
            }
        )
        item.usage.add(response.get("usage"))
        verdict = json.loads(output_text(response))
        item.claims, item.trap = verdict["claims"], verdict["trap"]
    except Exception as error:
        item.error = f"{type(error).__name__}: {error}"[:300]


def play(scenario: dict, variant: str, balu: Agent, client: Client, sim: str) -> Checked:
    item = Checked(variant, Result(scenario))
    try:
        converse(scenario, balu, client, sim, item.result)
    except Exception as error:  # report the error and go on with the next scenario
        item.error = f"{type(error).__name__}: {error}"[:300]
    return item


def evaluate(args: argparse.Namespace, client: Client = create_response) -> GroundingRun:
    data = tomllib.loads(SETS[args.set].read_text(encoding="utf-8"))
    scenarios = select(data["scenario"], args.scenarios)
    agents = {
        "with": Agent(model=args.model, reasoning=args.reasoning),
        "without": BareAgent(model=args.model, reasoning=args.reasoning),
    }
    agents = {v: agents[v] for v in args.variants}
    jobs = [(s, v) for v in agents for s in scenarios]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        checked = list(pool.map(lambda j: play(j[0], j[1], agents[j[1]], client, args.sim), jobs))
    # One grader call after another, so that each reuses the cached knowledge prefix.
    for item in checked:
        if not item.error:
            judge(item, args.grader, client)
    return GroundingRun(
        date=datetime.now(UTC).strftime("%Y-%m-%d %H:%M"),
        commit=commit(),
        set_name=args.set,
        set_version=data["version"],
        balu_model=args.model,
        reasoning=args.reasoning,
        prompt_versions={v: a.prompt_version for v, a in agents.items()},
        sim_model=args.sim,
        grader_model=args.grader,
        checked=checked,
    )


def parse(argv: list[str] | None = None) -> argparse.Namespace:
    env = os.environ.get
    parser = argparse.ArgumentParser(prog="python -m evaluation.grounding", description=__doc__)
    parser.add_argument("--set", choices=sorted(SETS), default=env("SET", "traps"))
    parser.add_argument("--scenarios", default=env("SCENARIOS", "all"))
    parser.add_argument("--variants", default=env("VARIANTS", "with,without"))
    parser.add_argument("--model", default=env("BALU_MODEL", "gpt-5.4-mini"))
    parser.add_argument("--reasoning", default=env("BALU_REASONING", "low"))
    parser.add_argument("--sim", default=env("SIM_MODEL", "gpt-5.4-mini"))
    parser.add_argument("--grader", default=env("GRADER_MODEL", "gpt-6.2-sol"))
    parser.add_argument("--workers", type=int, default=int(env("WORKERS", "6")))
    parser.add_argument("--out", type=Path, default=Path(env("REPORT_DIR", str(REPORTS))))
    args = parser.parse_args(argv)
    args.variants = [v.strip() for v in args.variants.split(",")]
    if not args.variants or set(args.variants) - set(VARIANTS):
        parser.error(f"--variants takes {', '.join(VARIANTS)}")
    return args


def main(argv: list[str] | None = None, client: Client = create_response) -> int:
    from .grounding_report import headline, markdown

    args = parse(argv)
    run = evaluate(args, client)
    args.out.mkdir(parents=True, exist_ok=True)
    stamp = run.date.replace(" ", "-").replace(":", "")
    path = args.out / f"{stamp}-grounding-{run.set_name}-{run.balu_model}.md"
    report = markdown(run)
    path.write_text(report, encoding="utf-8")
    print(f"{headline(run)}\nReport: {path}")
    if os.environ.get("GITHUB_ACTIONS"):
        annotate("Groundedness", headline(run))
        print(f"::group::Groundedness report\n{report}\n::endgroup::")
        if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(summary, "a", encoding="utf-8") as file:
                file.write(report + "\n")
    return 1 if any(c.error for c in run.checked) else 0


if __name__ == "__main__":
    raise SystemExit(main())
