"""LLM grading of one conversation for spike 2.1 (indicative, not the evaluation of #12)."""

import json
import os

from . import knowledge
from .openai_api import create_response, output_text
from .prompts import GRADER

SCHEMA = {
    "type": "object",
    "properties": {
        "results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "met": {"type": "boolean"},
                    "reason": {"type": "string"},
                },
                "required": ["id", "met", "reason"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["results"],
    "additionalProperties": False,
}


def references(refs: list[str]) -> str:
    known = knowledge.entries()
    texts = []
    for ref in refs:
        texts.append(known[ref] if "#" in ref else knowledge.read(ref))
    return "\n\n".join(texts) or "(none)"


def criteria(scenario: dict, general: list[str]) -> list[tuple[str, str]]:
    own = [(f"{scenario['id']}.{n}", c) for n, c in enumerate(scenario["criteria"], 1)]
    return own + [(f"G{n}", c) for n, c in enumerate(general, 1)]


def grade(scenario: dict, general: list[str], transcript: str) -> dict[str, bool]:
    items = criteria(scenario, general)
    listing = "\n".join(f"{cid}: {text}" for cid, text in items)
    prompt = (
        f"# Criteria\n{listing}\n\n# Conversation\n{transcript}\n\n"
        f"# Relevant knowledge\n{references(scenario['knowledge'])}"
    )
    response, _ = create_response(
        {
            "model": os.environ.get("GRADER_MODEL", "gpt-6.2-sol"),
            "instructions": GRADER,
            "input": prompt,
            "store": False,
            "text": {"format": {"type": "json_schema", "name": "grades", "schema": SCHEMA}},
        }
    )
    results = json.loads(output_text(response))["results"]
    graded = {r["id"]: r["met"] for r in results}
    return {cid: graded.get(cid, False) for cid, _ in items}
