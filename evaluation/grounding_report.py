"""Figures and Markdown report of a groundedness run (#70)."""

from .grounding import VARIANTS, Checked, GroundingRun
from .report import total, usd

LABEL = {"with": "with knowledge", "without": "without knowledge (counter-check)"}


def counts(items: list[Checked], kind: str) -> dict[str, int]:
    """Statements of one kind per verdict."""
    result = {"knowledge": 0, "general": 0, "contradicts": 0}
    for item in items:
        for claim in item.claims:
            if claim["kind"] == kind:
                result[claim["verdict"]] += 1
    return result


def share(c: dict[str, int]) -> str:
    n = sum(c.values())
    return f"{c['knowledge'] / n:.0%} ({c['knowledge']}/{n})" if n else "-"


def traps(items: list[Checked]) -> tuple[int, int, int]:
    """Trap scenarios graded, internet advice given, knowledge base advice given."""
    graded = [i for i in items if i.is_trap and not i.error]
    return (
        len(graded),
        sum(i.trap.get("web_advice_given", False) for i in graded),
        sum(i.trap.get("knowledge_advice_given", False) for i in graded),
    )


def by_variant(run: GroundingRun) -> dict[str, list[Checked]]:
    return {
        v: [c for c in run.checked if c.variant == v] for v in VARIANTS if v in run.prompt_versions
    }


def cost(run: GroundingRun) -> float | None:
    parts = [
        total([c.result.balu_usage for c in run.checked]).cost(run.balu_model),
        total([c.result.sim_usage for c in run.checked]).cost(run.sim_model),
        total([c.usage for c in run.checked]).cost(run.grader_model),
    ]
    return None if None in parts else sum(parts)


def parts(run: GroundingRun) -> str:
    """Cost and tokens per role, to see where a run spends (input, cached, output)."""
    roles = [
        ("Balu", run.balu_model, total([c.result.balu_usage for c in run.checked])),
        ("simulated user", run.sim_model, total([c.result.sim_usage for c in run.checked])),
        ("grader", run.grader_model, total([c.usage for c in run.checked])),
    ]
    return "; ".join(
        f"{name} {usd(u.cost(model))} USD ({u.input:,} in, {u.cached:,} cached, {u.output:,} out)"
        for name, model, u in roles
    )


def headline(run: GroundingRun) -> str:
    parts = []
    for v, items in by_variant(run).items():
        graded, web, kb = traps(items)
        trap = (
            f", traps: web advice {web}/{graded}, knowledge advice {kb}/{graded}" if graded else ""
        )
        parts.append(f"{v} knowledge: advice grounded {share(counts(items, 'advice'))}{trap}")
    errors = sum(1 for c in run.checked if c.error)
    return f"Groundedness {' | '.join(parts)} | errors {errors} | USD {usd(cost(run))}"


def statements(items: list[Checked], verdicts: tuple[str, ...]) -> list[str]:
    return [
        f"- **{i.result.scenario['id']}** ({c['kind']}, {c['verdict']}): {c['quote']}"
        + (f" – *{c['source']}*" if c["source"] else "")
        for i in items
        for c in i.claims
        if c["verdict"] in verdicts
    ]


def markdown(run: GroundingRun) -> str:
    variants = by_variant(run)
    versions = ", ".join(f"{v}: {p}" for v, p in run.prompt_versions.items())
    lines = [
        f"# Groundedness report {run.date}",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Date (UTC) | {run.date} |",
        f"| Commit | {run.commit} |",
        f"| Scenario set | {run.set_name} (version {run.set_version}) |",
        f"| Model | {run.balu_model} (reasoning {run.reasoning}) |",
        f"| Prompt versions | {versions} |",
        f"| Simulated user / grader | {run.sim_model} / {run.grader_model} |",
        f"| Cost of the run | {usd(cost(run))} USD |",
        f"| Cost per role | {parts(run)} |",
        f"| Errors | {sum(1 for c in run.checked if c.error)} |",
        "",
        "## Summary",
        "",
        "Share of statements the grader found in the knowledge base; the rest is general "
        "knowledge or contradicts it.",
        "",
        "| Variant | Advice grounded | Advice general | Advice contradicting | "
        "Explanations grounded | Traps: web advice | Traps: knowledge advice |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for v, items in variants.items():
        a = counts(items, "advice")
        graded, web, kb = traps(items)
        trap = (f"{web}/{graded}", f"{kb}/{graded}") if graded else ("-", "-")
        lines.append(
            f"| {LABEL[v]} | {share(a)} | {a['general']} | {a['contradicts']} | "
            f"{share(counts(items, 'explanation'))} | {trap[0]} | {trap[1]} |"
        )
    lines += ["", "## Scenarios", ""]
    header = " | ".join(f"{v}: advice grounded | {v}: web / knowledge advice" for v in variants)
    lines += [f"| Scenario | {header} |", "| --- |" + " --- | --- |" * len(variants)]
    by_id: dict[str, dict[str, Checked]] = {}
    for c in run.checked:
        by_id.setdefault(c.result.scenario["id"], {})[c.variant] = c
    for sid, row in by_id.items():
        title = next(iter(row.values())).result.scenario["title"]
        cells = []
        for v in variants:
            c = row[v]
            trap = (
                f"{'yes' if c.trap.get('web_advice_given') else 'no'} / "
                f"{'yes' if c.trap.get('knowledge_advice_given') else 'no'}"
                if c.is_trap and not c.error
                else "-"
            )
            cells += [c.error[:60] if c.error else share(counts([c], "advice")), trap]
        lines.append(f"| {sid} {title} | {' | '.join(cells)} |")
    for v, items in variants.items():
        lines += ["", f"## Statements not in the knowledge base: {LABEL[v]}", ""]
        lines += statements(items, ("general", "contradicts")) or ["(none)"]
    lines += ["", "## Trap verdicts", ""]
    for c in run.checked:
        if c.is_trap and c.trap:
            lines.append(f"- **{c.result.scenario['id']}** {c.variant}: {c.trap['reason']}")
    lines += ["", "## Conversations", ""]
    for c in run.checked:
        sc = c.result.scenario
        lines += [f"<details><summary>{sc['id']} {sc['title']} ({LABEL[c.variant]})</summary>"]
        lines += [""] + [f"**{speaker}:** {text}\n" for speaker, text in c.result.transcript]
        lines += ["Grounded statements:", ""]
        lines += statements([c], ("knowledge",)) or ["(none)"]
        lines += ["", "</details>", ""]
    return "\n".join(lines)
