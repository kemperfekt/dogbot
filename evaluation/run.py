"""Evaluation run (story 1.2, ADR-005): play the test set, grade it, write a report.

Usage: uv run python -m evaluation.run [--scenarios all|smoke|S01-S05,S17] [--runs 2] [--model ...]
Needs OPENAI_API_KEY. Writes one report per run to evaluation/reports/ and prints the score.
Exits with 1 if a conversation fails or the score gate (#21) is missed.
"""

import argparse
import os
import subprocess
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

from dogbot.agent import Agent
from dogbot.openai_api import BUDGET_CODES, Client, create_response

from .conversation import play
from .report import Run, gate, headline, markdown, prometheus

TESTSET = Path("evaluation/testset.toml")
REPORTS = Path("evaluation/reports")
# One scenario per category plus every edge case: a cheap check for pull requests.
SMOKE = "S01,S07,S09,S13,S16,S17,S18,S19"


def select(scenarios: list[dict], spec: str) -> list[dict]:
    """Scenarios by `all`, `smoke` or a list of IDs and ranges such as `S01-S05,S17`."""
    spec = {"all": f"{scenarios[0]['id']}-{scenarios[-1]['id']}", "smoke": SMOKE}.get(spec, spec)
    chosen = []
    for part in spec.split(","):
        first, _, last = part.strip().partition("-")
        chosen += [s["id"] for s in scenarios if first <= s["id"] <= (last or first)]
    if not chosen:
        raise SystemExit(f"No scenario matches {spec!r}")
    return [s for s in scenarios if s["id"] in chosen]


def commit() -> str:
    if sha := os.environ.get("GITHUB_SHA"):
        return sha[:12]
    try:
        out = subprocess.run(["git", "rev-parse", "--short=12", "HEAD"], capture_output=True)
        return out.stdout.decode().strip() or "unknown"
    except OSError:
        return "unknown"


def evaluate(args: argparse.Namespace, client: Client = create_response) -> Run:
    testset = tomllib.loads(TESTSET.read_text(encoding="utf-8"))
    scenarios = select(testset["scenario"], args.scenarios)
    balu = Agent(model=args.model, reasoning=args.reasoning)
    general = testset["general_criteria"]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(
            pool.map(lambda s: play(s, general, balu, client, args.sim, args.grader), scenarios)
        )
    return Run(
        date=datetime.now(UTC).strftime("%Y-%m-%d %H:%M"),
        commit=commit(),
        testset_version=testset["version"],
        balu_model=balu.model,
        reasoning=balu.reasoning,
        prompt_version=balu.prompt_version,
        sim_model=args.sim,
        grader_model=args.grader,
        results=results,
    )


def write(run: Run, directory: Path, number: int = 0) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    stamp = run.date.replace(" ", "-").replace(":", "")
    suffix = f"-run{number}" if number else ""
    path = directory / f"{stamp}-{run.balu_model}{suffix}.md"
    path.write_text(markdown(run), encoding="utf-8")
    return path


def parse(argv: list[str] | None = None) -> argparse.Namespace:
    env = os.environ.get
    parser = argparse.ArgumentParser(prog="python -m evaluation.run", description=__doc__)
    parser.add_argument("--scenarios", default=env("SCENARIOS", "all"))
    parser.add_argument("--model", default=env("BALU_MODEL", "gpt-5.4-mini"))
    parser.add_argument("--reasoning", default=env("BALU_REASONING", "low"))
    parser.add_argument("--sim", default=env("SIM_MODEL", "gpt-5.4-mini"))
    parser.add_argument("--grader", default=env("GRADER_MODEL", "gpt-6.2-sol"))
    parser.add_argument("--runs", type=int, default=int(env("RUNS", "1")))
    parser.add_argument("--workers", type=int, default=int(env("WORKERS", "6")))
    parser.add_argument("--out", type=Path, default=Path(env("REPORT_DIR", str(REPORTS))))
    # Outcome figures for the Pushgateway (docs/outcome-kpis.md); written before the gate.
    parser.add_argument("--metrics", type=Path, default=env("METRICS_FILE") or None)
    return parser.parse_args(argv)


def budget_exhausted(error: str) -> bool:
    """True for HTTP 429 errors that mean no credits or a spend limit (docs/openai.md)."""
    return "429" in error and (
        any(code in error for code in BUDGET_CODES) or "credits" in error or "spend limit" in error
    )


def annotate(title: str, text: str) -> None:
    print(f"::notice title={title}::" + text.replace("%", "%25").replace("\n", "%0A"))


def main(argv: list[str] | None = None, client: Client = create_response) -> int:
    args = parse(argv)
    runs = []
    # Runs one after another, not in parallel, to stay within the rate limit.
    for number in range(1, args.runs + 1):
        run = evaluate(args, client)
        runs.append(run)
        path = write(run, args.out, number if args.runs > 1 else 0)
        line = headline(run)
        print(f"{line}\nReport: {path}")
        if os.environ.get("GITHUB_ACTIONS"):
            report = path.read_text(encoding="utf-8")
            annotate(f"Evaluation run {number}", line)
            annotate(f"Evaluation details run {number}", report.split("\n## Conversations")[0])
            # The full report with the conversations also goes to the job log, which
            # can be read through the API (the job summary cannot), for spot checks (#13).
            print(f"::group::Report run {number}\n{report}\n::endgroup::")
            if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
                with open(summary, "a", encoding="utf-8") as file:
                    file.write(report + "\n")
    if args.metrics:
        args.metrics.write_text(prometheus(runs, time.time()), encoding="utf-8")
    passed, line = gate(runs)
    print(line)
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::{'notice' if passed else 'error'} title=Score gate::{line.replace('%', '%25')}")
    errors = any(r.error for run in runs for r in run.results)
    if any(budget_exhausted(r.error) for run in runs for r in run.results):
        print(
            "::error title=OpenAI budget exhausted::No credits or a spend limit reached, "
            "see docs/openai.md"
        )
    return 1 if errors or not passed else 0


if __name__ == "__main__":
    raise SystemExit(main())
