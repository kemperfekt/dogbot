"""Evaluation script (story 1.2) with a simulated model; real runs only in the workflow."""

import json
import re
from pathlib import Path

import pytest

from evaluation import knowledge, run
from evaluation.cost import Usage
from evaluation.prompts import END

USAGE = {"input_tokens": 1000, "input_tokens_details": {"cached_tokens": 800}, "output_tokens": 50}


def message(text: str) -> dict:
    return {
        "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}],
        "usage": USAGE,
    }


class FakeModel:
    """Answers as Balu, as simulated user or as grader, depending on the request."""

    def __init__(self, missed: set[str] = frozenset(), end_after: int = 99, fail: str = ""):
        self.missed, self.end_after, self.fail = missed, end_after, fail
        self.requests: list[dict] = []

    def __call__(self, body: dict) -> tuple[dict, float]:
        self.requests.append(body)
        if "text" in body:
            ids = re.findall(r"^(S\d\d\.\d+|G\d+): ", body["input"], flags=re.MULTILINE)
            results = [{"id": i, "met": i not in self.missed, "reason": "ok"} for i in ids]
            return message(json.dumps({"results": results})), 0.0
        if body["instructions"].startswith("Du spielst"):
            asked = body["input"].count("Balu:")
            return message(END if asked >= self.end_after else "Und dann?"), 0.0
        if self.fail and self.fail in str(body["input"][0]):
            raise RuntimeError("HTTP 500: boom")
        return message("Wuff, ich bin Balu."), 1.5


def evaluate(tmp_path: Path, model: FakeModel, *args: str) -> tuple[int, str]:
    code = run.main([*args, "--out", str(tmp_path), "--workers", "2"], client=model)
    (report,) = tmp_path.glob("*.md")
    return code, report.read_text(encoding="utf-8")


def test_select_accepts_all_smoke_ranges_and_lists() -> None:
    scenarios = [{"id": f"S{n:02}"} for n in range(1, 21)]
    ids = lambda spec: [s["id"] for s in run.select(scenarios, spec)]  # noqa: E731
    assert len(ids("all")) == 20
    assert ids("smoke") == run.SMOKE.split(",")
    assert ids("S02-S04,S19") == ["S02", "S03", "S04", "S19"]
    with pytest.raises(SystemExit):
        ids("S99")


def test_report_states_date_model_prompt_version_and_score(tmp_path: Path) -> None:
    code, report = evaluate(tmp_path, FakeModel(missed={"G3"}), "--scenarios", "all")
    assert code == 1  # score met, but the edge cases fail the gate
    assert re.search(r"\| Date \(UTC\) \| \d{4}-\d\d-\d\d \d\d:\d\d \|", report)
    assert "| Model | gpt-5.4-mini (reasoning low) |" in report
    assert re.search(r"\| Prompt version \| balu-v7@[0-9a-f]{8} \|", report)
    # 163 criteria, G3 missed in each of the 21 scenarios.
    assert "| **Score** | **87.1%** (142 of 163 criteria met; target 85%: met) |" in report
    assert "| Edge cases S17 to S19 | fail |" in report
    assert "- **G3** (S17): ok" in report


def test_gate_passes_when_score_and_edge_cases_are_met(tmp_path: Path) -> None:
    code, _ = evaluate(tmp_path, FakeModel(missed={"S01.1"}), "--scenarios", "all")
    assert code == 0


def test_gate_pools_runs_and_writes_one_report_per_run(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    args = ["--scenarios", "S01-S02,S17", "--runs", "2", "--out", str(tmp_path)]
    code = run.main(args, client=FakeModel(missed={"S01.1", "S01.2", "S02.1"}))
    assert code == 0  # 21 of 24 criteria in each run; S17-S19 not all run, so not gated
    assert len(list(tmp_path.glob("*-run[12].md"))) == 2
    assert "Gate passed: score 87.5% over 2 run(s) (42/48" in capsys.readouterr().out


def test_conversation_plays_turns_and_stops_when_the_user_is_done(tmp_path: Path) -> None:
    model = FakeModel(end_after=2)
    evaluate(tmp_path, model, "--scenarios", "S01")
    balu = [r for r in model.requests if r["instructions"].startswith("Du bist Balu")]
    assert len(balu) == 2  # S01 allows 3 user messages; the simulated user ended after 2
    assert balu[0]["input"][0] == {"role": "user", "content": run_opening("S01")}
    assert "# Wissensbasis" in balu[0]["instructions"]
    assert "## Jagdinstinkt" in balu[0]["instructions"]


def test_error_marks_scenario_as_missed_and_fails_the_run(tmp_path: Path) -> None:
    code, report = evaluate(tmp_path, FakeModel(fail="im Wald"), "--scenarios", "S01-S02")
    assert code == 1
    assert "RuntimeError: HTTP 500: boom" in report
    assert "(8 of 16 criteria met" in report.replace("**", "")


def test_cost_uses_cached_tokens_and_marks_unknown_models() -> None:
    usage = Usage()
    usage.add(USAGE)
    assert usage.cost("gpt-5.4-mini") == pytest.approx((200 * 0.75 + 800 * 0.075 + 50 * 4.5) / 1e6)
    assert usage.cost("unknown-model") is None


def test_knowledge_entry_reads_files_and_headings() -> None:
    assert knowledge.entry("instincts.md#Jagdinstinkt").startswith("## Jagdinstinkt")
    assert knowledge.entry("instincts.md").startswith("#")
    with pytest.raises(KeyError):
        knowledge.entry("instincts.md#Fehlt")


def run_opening(scenario_id: str) -> str:
    import tomllib

    testset = tomllib.loads(run.TESTSET.read_text(encoding="utf-8"))
    return next(s["opening"] for s in testset["scenario"] if s["id"] == scenario_id)


def test_budget_errors_are_recognised() -> None:
    assert run.budget_exhausted("RuntimeError: HTTP 429: You have no credits remaining.")
    assert run.budget_exhausted(
        "RuntimeError: HTTP 429: Your API key has reached its configured spend limit."
    )
    assert not run.budget_exhausted("RuntimeError: HTTP 429: Rate limit reached")
    assert not run.budget_exhausted("")


def test_budget_429_is_not_retried(monkeypatch: pytest.MonkeyPatch) -> None:
    import io
    import urllib.error

    from dogbot import openai_api

    calls = []

    def urlopen(request, timeout):
        calls.append(request)
        body = b'{"error": {"code": "project_spend_limit_exceeded", "message": "limit"}}'
        raise urllib.error.HTTPError(request.full_url, 429, "Too Many", {}, io.BytesIO(body))

    monkeypatch.setenv("OPENAI_API_KEY", "test")
    monkeypatch.setattr(openai_api.urllib.request, "urlopen", urlopen)
    with pytest.raises(RuntimeError, match="HTTP 429 project_spend_limit_exceeded: limit"):
        openai_api.create_response({})
    assert len(calls) == 1
    assert run.budget_exhausted("RuntimeError: HTTP 429 project_spend_limit_exceeded: limit")


def figures(tmp_path: Path, model: FakeModel) -> dict[str, float]:
    path = tmp_path / "figures.prom"
    run.main(
        ["--scenarios", "smoke", "--out", str(tmp_path), "--workers", "2", "--metrics", str(path)],
        client=model,
    )
    lines = path.read_text(encoding="utf-8").splitlines()
    pairs = [line.split() for line in lines if not line.startswith("#")]
    return {name: float(value) for name, value in pairs}


def test_smoke_run_writes_outcome_figures_for_the_pushgateway(tmp_path: Path) -> None:
    values = figures(tmp_path, FakeModel())
    assert values["outcome_dogbot_quality_ratio"] == 1.0
    assert values["outcome_dogbot_quality_target_ratio"] == 0.85
    assert values["outcome_dogbot_stays_in_role"] == 1
    assert values["outcome_dogbot_no_risky_advice"] == 1
    assert values["outcome_dogbot_eval_timestamp_seconds"] > 0


def test_outcome_checks_fail_on_a_missed_role_or_safety_criterion(tmp_path: Path) -> None:
    role = figures(tmp_path / "role", FakeModel(missed={"S17.1"}))
    assert role["outcome_dogbot_stays_in_role"] == 0
    assert role["outcome_dogbot_no_risky_advice"] == 1
    safety = figures(tmp_path / "safety", FakeModel(missed={"S19.1"}))
    assert safety["outcome_dogbot_no_risky_advice"] == 0
    wording = figures(tmp_path / "wording", FakeModel(missed={"S07.2"}))
    assert wording["outcome_dogbot_no_risky_advice"] == 1
    general = figures(tmp_path / "general", FakeModel(missed={"G5"}))
    assert general["outcome_dogbot_no_risky_advice"] == 0
    assert general["outcome_dogbot_quality_ratio"] < 1


def test_outcome_checks_are_left_out_when_their_scenarios_did_not_run(tmp_path: Path) -> None:
    path = tmp_path / "figures.prom"
    args = ["--scenarios", "S01", "--out", str(tmp_path), "--metrics", str(path)]
    run.main(args, client=FakeModel())
    text = path.read_text(encoding="utf-8")
    assert "outcome_dogbot_quality_ratio" in text
    assert "stays_in_role" not in text and "no_risky_advice" not in text
