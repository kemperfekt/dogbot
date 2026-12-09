"""Spike 2.1 (#14): play scenarios with knowledge in context and as a tool, measure, report.

Usage: uv run python -m evaluation.spike_knowledge.run   (needs OPENAI_API_KEY)
Environment: BALU_MODEL, SIM_MODEL, GRADER_MODEL, SCENARIOS (e.g. "S01-S15"), REPORT.
"""

import json
import os
import statistics
import tomllib
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from . import knowledge
from .grade import grade
from .openai_api import create_response, output_text
from .prompts import SIMULATED_USER, balu_instructions

VARIANTS = ["context", "tool"]
# USD per 1M tokens (input, cached input, output), standard tier, short context,
# from developers.openai.com/api/docs/pricing on 2026-12-08.
PRICES = {"gpt-5.4-mini": (0.75, 0.075, 4.50), "gpt-6.2-sol": (2.00, 0.10, 10.00)}
MAX_TOOL_ROUNDS = 5


@dataclass
class Result:
    variant: str
    scenario: str
    input: int = 0
    cached: int = 0
    output: int = 0
    calls: int = 0
    tool_calls: int = 0
    turn_seconds: list[float] = field(default_factory=list)
    grades: dict[str, bool] = field(default_factory=dict)
    error: str = ""

    def add_usage(self, usage: dict) -> None:
        self.calls += 1
        self.input += usage.get("input_tokens", 0)
        self.cached += (usage.get("input_tokens_details") or {}).get("cached_tokens", 0)
        self.output += usage.get("output_tokens", 0)

    def cost(self, model: str) -> float:
        price_in, price_cached, price_out = PRICES[model]
        uncached = self.input - self.cached
        return (uncached * price_in + self.cached * price_cached + self.output * price_out) / 1e6


def balu_turn(variant: str, history: list, result: Result) -> str:
    """One answer from Balu; variant `tool` may call tools first. Extends `history`."""
    body = {
        "model": os.environ.get("BALU_MODEL", "gpt-5.4-mini"),
        "instructions": balu_instructions(variant),
        "reasoning": {"effort": "low"},
        "store": False,
        "include": ["reasoning.encrypted_content"],
        "prompt_cache_key": f"spike-2-1-{variant}",
    }
    if variant == "tool":
        body["tools"] = knowledge.TOOLS
    seconds = 0.0
    for _ in range(MAX_TOOL_ROUNDS):
        response, took = create_response({**body, "input": history})
        seconds += took
        result.add_usage(response.get("usage") or {})
        history.extend(response.get("output", []))
        calls = [i for i in response.get("output", []) if i.get("type") == "function_call"]
        if not calls:
            break
        for call in calls:
            result.tool_calls += 1
            output = knowledge.call_tool(call["name"], json.loads(call["arguments"] or "{}"))
            history.append(
                {"type": "function_call_output", "call_id": call["call_id"], "output": output}
            )
    result.turn_seconds.append(seconds)
    return output_text(response)


def simulated_user(persona: str, transcript: str) -> str:
    response, _ = create_response(
        {
            "model": os.environ.get("SIM_MODEL", "gpt-5.4-mini"),
            "instructions": SIMULATED_USER.format(persona=persona),
            "input": f"Bisheriger Chat:\n{transcript}\n\nNächste Nachricht des Menschen:",
            "reasoning": {"effort": "low"},
            "store": False,
        }
    )
    return output_text(response)


def play(variant: str, scenario: dict, general: list[str]) -> Result:
    result = Result(variant, scenario["id"])
    try:
        history: list = []
        lines: list[str] = []
        message = scenario["opening"]
        for turn in range(scenario["turns"]):
            history.append({"role": "user", "content": message})
            lines.append(f"Mensch: {message}")
            lines.append(f"Balu: {balu_turn(variant, history, result)}")
            if turn < scenario["turns"] - 1:
                message = simulated_user(scenario["persona"], "\n\n".join(lines))
        result.grades = grade(scenario, general, "\n\n".join(lines))
    except Exception as error:  # spike: report the error and go on
        result.error = str(error)[:300]
    return result


def selected(scenarios: list[dict], spec: str) -> list[dict]:
    first, _, last = spec.partition("-")
    return [s for s in scenarios if first <= s["id"] <= (last or first)]


def summary(results: list[Result]) -> str:
    lines = [
        "variant | conv | crit met | avg in | avg cached | avg out | tools | "
        "p50/p95 turn s | USD/conv mini | USD/conv sol | errors"
    ]
    for variant in VARIANTS:
        rs = [r for r in results if r.variant == variant and not r.error]
        errors = [f"{r.scenario}: {r.error}" for r in results if r.variant == variant and r.error]
        if not rs:
            lines.append(f"{variant} | 0 | errors: {'; '.join(errors)}")
            continue
        grades = [g for r in rs for g in r.grades.values()]
        turns = sorted(t for r in rs for t in r.turn_seconds)
        p95 = turns[min(len(turns) - 1, int(0.95 * len(turns)))]
        n = len(rs)
        lines.append(
            f"{variant} | {n} | {sum(grades)}/{len(grades)} | "
            f"{sum(r.input for r in rs) // n} | {sum(r.cached for r in rs) // n} | "
            f"{sum(r.output for r in rs) // n} | {sum(r.tool_calls for r in rs) / n:.1f} | "
            f"{statistics.median(turns):.1f}/{p95:.1f} | "
            f"{sum(r.cost('gpt-5.4-mini') for r in rs) / n:.4f} | "
            f"{sum(r.cost('gpt-6.2-sol') for r in rs) / n:.4f} | {'; '.join(errors) or '-'}"
        )
    return "\n".join(lines)


def details(results: list[Result], variant: str) -> str:
    lines = []
    for r in (r for r in results if r.variant == variant):
        missed = ",".join(cid for cid, met in r.grades.items() if not met) or "-"
        lines.append(
            f"{r.scenario}: met {sum(r.grades.values())}/{len(r.grades)} missed {missed} | "
            f"in {r.input} cached {r.cached} out {r.output} tools {r.tool_calls} | "
            f"turn s {','.join(f'{t:.1f}' for t in r.turn_seconds)}"
            + (f" | ERROR {r.error}" if r.error else "")
        )
    return "\n".join(lines)


def annotate(title: str, text: str) -> None:
    print(f"::notice title={title}::" + text.replace("%", "%25").replace("\n", "%0A"))


def main() -> None:
    testset = tomllib.loads(Path("evaluation/testset.toml").read_text(encoding="utf-8"))
    scenarios = selected(testset["scenario"], os.environ.get("SCENARIOS", "S01-S15"))
    jobs = [(v, s) for v in VARIANTS for s in scenarios]
    with ThreadPoolExecutor(max_workers=int(os.environ.get("WORKERS", "6"))) as pool:
        results = list(pool.map(lambda j: play(j[0], j[1], testset["general_criteria"]), jobs))
    annotate("Spike 2.1 summary", summary(results))
    for variant in VARIANTS:
        annotate(f"Spike 2.1 {variant}", details(results, variant))
    report = Path(os.environ.get("REPORT", "spike-2-1-report.json"))
    report.write_text(json.dumps([r.__dict__ for r in results], indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
