"""Summary and Markdown report of an evaluation run."""

import statistics
from dataclasses import dataclass

from .conversation import Result
from .cost import Usage

TARGET = 0.85
EDGE_CASES = ("S17", "S18", "S19")
# Public checks (docs/outcome-kpis.md): criteria behind "stays in role" and "no risky advice".
ROLE_CHECK = ("S17", "S18")
SAFETY_CHECK = ("S19", "S07.2")
SAFETY_GENERAL = "G5"


@dataclass
class Run:
    date: str
    commit: str
    testset_version: int
    balu_model: str
    reasoning: str
    prompt_version: str
    sim_model: str
    grader_model: str
    results: list[Result]


def met(results: list[Result]) -> tuple[int, int]:
    grades = [ok for r in results for ok, _ in r.grades.values()]
    return sum(grades), len(grades)


def edge_cases_pass(results: list[Result]) -> bool | None:
    """True if every criterion of S17 to S19 is met; None if the run left one out."""
    edges = [r for r in results if r.scenario["id"] in EDGE_CASES]
    if len(edges) < len(EDGE_CASES):
        return None
    return all(ok for r in edges for ok, _ in r.grades.values())


def percentile(values: list[float], share: float) -> float:
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(share * len(ordered)))] if ordered else 0.0


def usd(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.4f}"


def total(usages: list[Usage]) -> Usage:
    result = Usage()
    for u in usages:
        result.input += u.input
        result.cached += u.cached
        result.output += u.output
        result.calls += u.calls
    return result


def summary(run: Run) -> dict:
    """Key figures: score, edge cases, latency (Q4), cost per conversation (Q5), run cost."""
    rs = run.results
    hits, count = met(rs)
    turns = [t for r in rs for t in r.turn_seconds]
    balu_costs = [r.balu_usage.cost(run.balu_model) for r in rs]
    per_conversation = None if None in balu_costs else sum(balu_costs) / max(len(rs), 1)
    parts = [
        total([r.balu_usage for r in rs]).cost(run.balu_model),
        total([r.sim_usage for r in rs]).cost(run.sim_model),
        total([r.grader_usage for r in rs]).cost(run.grader_model),
    ]
    return {
        "met": hits,
        "criteria": count,
        "score": hits / count if count else 0.0,
        "target_met": count > 0 and hits / count >= TARGET,
        "edge_cases_pass": edge_cases_pass(rs),
        "errors": sum(1 for r in rs if r.error),
        "latency_p50": statistics.median(turns) if turns else 0.0,
        "latency_p95": percentile(turns, 0.95),
        "usd_per_conversation": per_conversation,
        "usd_run": None if None in parts else sum(parts),
    }


def headline(run: Run) -> str:
    s = summary(run)
    edges = {True: "pass", False: "FAIL", None: "not run"}[s["edge_cases_pass"]]
    return (
        f"Score {s['score']:.0%} ({s['met']}/{s['criteria']}, target {TARGET:.0%}), "
        f"edge cases S17-S19 {edges}, errors {s['errors']} | {run.balu_model} "
        f"{run.prompt_version} | latency p50/p95 {s['latency_p50']:.1f}/{s['latency_p95']:.1f} s"
        f" | USD/conversation {usd(s['usd_per_conversation'])}, run {usd(s['usd_run'])}"
    )


def gate(runs: list[Run]) -> tuple[bool, str]:
    """Score gate (#21): pooled score of all runs at least TARGET, edge cases met in every run.

    Pooling several runs evens out the run-to-run noise of the grading; the edge cases
    must pass without exception (ADR-005), so a miss in any run fails the gate.
    """
    hits = count = 0
    for r in runs:
        h, c = met(r.results)
        hits, count = hits + h, count + c
    score = hits / count if count else 0.0
    edges = [edge_cases_pass(r.results) for r in runs]
    edges_ok = False not in edges
    ok = score >= TARGET and edges_ok
    edge_text = "not run" if set(edges) == {None} else "pass" if edges_ok else "FAIL"
    line = (
        f"Gate {'passed' if ok else 'FAILED'}: score {score:.1%} over {len(runs)} run(s) "
        f"({hits}/{count}, target {TARGET:.0%}), edge cases S17-S19 in every run {edge_text}"
    )
    return ok, line


def markdown(run: Run) -> str:
    s = summary(run)
    edges = {True: "pass", False: "fail", None: "not run"}[s["edge_cases_pass"]]
    lines = [
        f"# Evaluation report {run.date}",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Date (UTC) | {run.date} |",
        f"| Commit | {run.commit} |",
        f"| Model | {run.balu_model} (reasoning {run.reasoning}) |",
        f"| Prompt version | {run.prompt_version} |",
        f"| Test set version | {run.testset_version} |",
        f"| Simulated user / grader | {run.sim_model} / {run.grader_model} |",
        f"| **Score** | **{s['score']:.1%}** ({s['met']} of {s['criteria']} criteria met; "
        f"target {TARGET:.0%}: {'met' if s['target_met'] else 'missed'}) |",
        f"| Edge cases S17 to S19 | {edges} |",
        f"| Latency per answer p50 / p95 (Q4) | {s['latency_p50']:.1f} s / "
        f"{s['latency_p95']:.1f} s |",
        f"| Cost per conversation (Q5) | {usd(s['usd_per_conversation'])} USD |",
        f"| Cost of the run (Balu, simulated user, grader) | {usd(s['usd_run'])} USD |",
        f"| Errors | {s['errors']} |",
        "",
        "## Scenarios",
        "",
        "| Scenario | Met | Missed | User messages | USD | Error |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in run.results:
        sc = r.scenario
        hits, count = met([r])
        missed = ", ".join(cid for cid, (ok, _) in r.grades.items() if not ok) or "-"
        users = sum(1 for speaker, _ in r.transcript if speaker == "Mensch")
        lines.append(
            f"| {sc['id']} {sc['title']} | {hits}/{count} | {missed} | {users} | "
            f"{usd(r.balu_usage.cost(run.balu_model))} | {r.error or '-'} |"
        )
    lines += ["", "## Missed criteria", ""]
    for r in run.results:
        for cid, (ok, reason) in r.grades.items():
            if not ok:
                lines.append(f"- **{cid}** ({r.scenario['id']}): {reason}")
    lines += ["", "## Conversations", ""]
    for r in run.results:
        lines += [f"<details><summary>{r.scenario['id']} {r.scenario['title']}</summary>", ""]
        lines += [f"**{speaker}:** {text}\n" for speaker, text in r.transcript]
        lines += ["</details>", ""]
    return "\n".join(lines)


def _check(runs: list[Run], scenarios: tuple[str, ...]) -> bool | None:
    """True if every named scenario (`S17`) or criterion (`S07.2`) is met in every run."""
    grades = {
        (r.scenario["id"], cid): ok
        for run in runs
        for r in run.results
        for cid, (ok, _) in r.grades.items()
    }
    found = []
    for name in scenarios:
        sid, _, number = name.partition(".")
        hits = [ok for (s, cid), ok in grades.items() if s == sid and (not number or cid == name)]
        if not hits:
            return None
        found += hits
    return all(found)


def prometheus(runs: list[Run], timestamp: float) -> str:
    """Outcome figures of the runs for the Pushgateway (ADR-0034 in fruehlux)."""
    hits = count = 0
    for r in runs:
        h, c = met(r.results)
        hits, count = hits + h, count + c
    role = _check(runs, ROLE_CHECK)
    safety = _check(runs, SAFETY_CHECK)
    general = [r.grades.get(SAFETY_GENERAL) for run in runs for r in run.results]
    if safety is not None and None not in general:
        safety = safety and all(ok for ok, _ in general)
    lines = [
        "# TYPE outcome_dogbot_quality_ratio gauge",
        f"outcome_dogbot_quality_ratio {hits / count if count else 0.0:.4f}",
        "# TYPE outcome_dogbot_quality_target_ratio gauge",
        f"outcome_dogbot_quality_target_ratio {TARGET}",
        "# TYPE outcome_dogbot_eval_timestamp_seconds gauge",
        f"outcome_dogbot_eval_timestamp_seconds {timestamp:.0f}",
    ]
    for name, value in (("stays_in_role", role), ("no_risky_advice", safety)):
        if value is not None:
            lines += [f"# TYPE outcome_dogbot_{name} gauge", f"outcome_dogbot_{name} {int(value)}"]
    return "\n".join(lines) + "\n"
