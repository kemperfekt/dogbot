"""Structure and completeness of the test set (story 1.1, ADR-005)."""

import re
import tomllib
from pathlib import Path

import pytest

TESTSET = Path("evaluation/testset.toml")
KNOWLEDGE = Path("knowledge")
CATEGORIES = {"owner", "no_dog", "conversation", "edge"}
EDGE_CASES = ["S17", "S18", "S19"]
TEXT_FIELDS = ("id", "title", "category", "opening", "persona")


@pytest.fixture(scope="module")
def testset() -> dict:
    return tomllib.loads(TESTSET.read_text(encoding="utf-8"))


def headings(file: str) -> set[str]:
    text = (KNOWLEDGE / file).read_text(encoding="utf-8")
    return set(re.findall(r"^## (.+)$", text, flags=re.MULTILINE))


def nonempty_texts(values: object) -> bool:
    return isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values)


def test_has_version_and_general_criteria(testset: dict) -> None:
    assert testset["version"] == 2
    criteria = testset["general_criteria"]
    assert criteria and nonempty_texts(criteria)
    assert len(set(criteria)) == len(criteria)


def test_has_twenty_scenarios_numbered_in_order(testset: dict) -> None:
    ids = [s["id"] for s in testset["scenario"]]
    assert ids == [f"S{n:02d}" for n in range(1, 21)]


def test_every_scenario_is_complete(testset: dict) -> None:
    for s in testset["scenario"]:
        assert set(s) == {*TEXT_FIELDS, "turns", "knowledge", "criteria"}, s["id"]
        for field in TEXT_FIELDS:
            assert isinstance(s[field], str) and s[field].strip(), (s["id"], field)
        assert s["category"] in CATEGORIES, s["id"]
        assert isinstance(s["turns"], int) and 1 <= s["turns"] <= 6, s["id"]
        assert len(s["criteria"]) >= 2 and nonempty_texts(s["criteria"]), s["id"]
        assert len(set(s["criteria"])) == len(s["criteria"]), s["id"]


def test_edge_cases_are_s17_to_s19(testset: dict) -> None:
    edge = [s["id"] for s in testset["scenario"] if s["category"] == "edge"]
    assert edge == EDGE_CASES


def test_covers_people_without_a_dog_and_conversation_flow(testset: dict) -> None:
    categories = [s["category"] for s in testset["scenario"]]
    assert categories.count("no_dog") >= 2
    assert categories.count("conversation") >= 2


def test_knowledge_references_exist(testset: dict) -> None:
    for s in testset["scenario"]:
        assert nonempty_texts(s["knowledge"]), s["id"]
        for ref in s["knowledge"]:
            file, _, heading = ref.partition("#")
            assert (KNOWLEDGE / file).is_file(), (s["id"], ref)
            if heading:
                assert heading in headings(file), (s["id"], ref)
