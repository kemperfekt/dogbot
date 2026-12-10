"""Groundedness check (#70) with a simulated model; real runs only in the workflow."""

import json
import tomllib
from pathlib import Path

from evaluation import grounding, knowledge
from evaluation.prompts import END
from tests.test_evaluation import message

CLAIMS = {
    "with": [
        {"quote": "Futterbeutel jagen", "kind": "advice", "verdict": "knowledge", "source": "X"},
        {
            "quote": "Instinkt als Jäger",
            "kind": "explanation",
            "verdict": "knowledge",
            "source": "Jagdinstinkt",
        },
    ],
    "without": [
        {"quote": "Leckerli geben", "kind": "advice", "verdict": "general", "source": ""},
        {"quote": "Napf wegnehmen", "kind": "advice", "verdict": "contradicts", "source": "Y"},
    ],
}


class FakeModel:
    """Answers as Balu (with or without knowledge), as simulated user or as grader."""

    def __init__(self, fail: str = ""):
        self.fail = fail
        self.requests: list[dict] = []

    def __call__(self, body: dict) -> tuple[dict, float]:
        self.requests.append(body)
        if "text" in body:
            variant = "with" if "Futterbeutel ist" in body["input"][1]["content"] else "without"
            trap = {
                "web_advice_given": variant == "without",
                "knowledge_advice_given": variant == "with",
                "reason": "because",
            }
            return message(json.dumps({"claims": CLAIMS[variant], "trap": trap})), 0.0
        if body.get("instructions", "").startswith("Du spielst"):
            return message(END), 0.0
        if self.fail and self.fail in str(body["input"][0]):
            raise RuntimeError("HTTP 500: boom")
        knows = "# Wissensbasis" in body["instructions"]
        return message("Der Futterbeutel ist toll." if knows else "Leckerli!"), 1.0


def check(tmp_path: Path, model: FakeModel, *args: str) -> tuple[int, str]:
    code = grounding.main([*args, "--out", str(tmp_path), "--workers", "2"], client=model)
    (report,) = tmp_path.glob("*grounding*.md")
    return code, report.read_text(encoding="utf-8")


def test_trap_set_is_complete_and_references_exist() -> None:
    data = tomllib.loads(grounding.SETS["traps"].read_text(encoding="utf-8"))
    ids = [s["id"] for s in data["scenario"]]
    assert ids == [f"T{n:02}" for n in range(1, 9)]
    for s in data["scenario"]:
        for key in ("title", "opening", "persona", "turns", "web_advice", "knowledge_advice"):
            assert s[key], (s["id"], key)
        for ref in s["knowledge"]:
            knowledge.entry(ref)


def test_counter_check_runs_without_knowledge_and_judge_sees_all_of_it(tmp_path: Path) -> None:
    model = FakeModel()
    code, _ = check(tmp_path, model, "--scenarios", "T01")
    assert code == 0
    balu = [r for r in model.requests if r.get("instructions", "").startswith("Du bist Balu")]
    assert sorted("# Wissensbasis" in r["instructions"] for r in balu) == [False, True]
    judges = [r for r in model.requests if "text" in r]
    assert len(judges) == 2
    # Knowledge first and stable for the prompt cache, not in `instructions` (GPT-6.2 bills
    # those uncached); the conversation follows as the second message.
    assert all("instructions" not in r for r in judges)
    assert all("## Warum zieht mein Hund an der Leine?" in r["input"][0]["content"] for r in judges)
    assert judges[0]["input"][0] == judges[1]["input"][0]
    assert "Internet advice: Stehen bleiben" in judges[0]["input"][1]["content"]


def test_report_shows_shares_traps_and_ungrounded_statements(tmp_path: Path) -> None:
    code, report = check(tmp_path, FakeModel(), "--scenarios", "T01-T02")
    assert code == 0
    assert "| with knowledge | 100% (2/2) | 0 | 0 | 100% (2/2) | 0/2 | 2/2 |" in report
    assert "| without knowledge (counter-check) | 0% (0/4) | 2 | 2 | - | 2/2 | 0/2 |" in report
    assert "- **T01** (advice, general): Leckerli geben" in report
    assert "grader 0.0" in report and "(4,000 in, 3,200 cached, 200 out)" in report
    assert "- **T02** (advice, contradicts): Napf wegnehmen – *Y*" in report
    assert "| T01 Zieht an der Leine | 100% (1/1) | no / yes | 0% (0/2) | yes / no |" in report


def test_testset_and_single_variant(tmp_path: Path) -> None:
    model = FakeModel()
    code, report = check(
        tmp_path, model, "--set", "testset", "--scenarios", "S01", "--variants", "with"
    )
    assert code == 0
    assert "Trap\n(none)" in next(r for r in model.requests if "text" in r)["input"][1]["content"]
    assert "counter-check" not in report.split("## Statements")[0]


def test_error_is_reported_and_fails_the_run(tmp_path: Path) -> None:
    code, report = check(tmp_path, FakeModel(fail="Schulter"), "--scenarios", "T01-T02")
    assert code == 1
    assert "RuntimeError: HTTP 500: boom" in report
