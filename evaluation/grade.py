"""LLM grading of one conversation against its criteria."""

import json

from dogbot.openai_api import Client, output_text

from . import knowledge
from .cost import Usage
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


def criteria(scenario: dict, general: list[str]) -> dict[str, str]:
    """Criterion IDs and texts: S01.1, S01.2, ... then G1, G2, ..."""
    own = {f"{scenario['id']}.{n}": c for n, c in enumerate(scenario["criteria"], 1)}
    return own | {f"G{n}": c for n, c in enumerate(general, 1)}


def grade(
    scenario: dict, general: list[str], transcript: str, model: str, client: Client, usage: Usage
) -> dict[str, tuple[bool, str]]:
    """Grade every criterion; a criterion the grader leaves out counts as not met."""
    items = criteria(scenario, general)
    listing = "\n".join(f"{cid}: {text}" for cid, text in items.items())
    refs = "\n\n".join(knowledge.entry(ref) for ref in scenario["knowledge"]) or "(none)"
    response, _ = client(
        {
            "model": model,
            "instructions": GRADER,
            "input": f"# Criteria\n{listing}\n\n# Conversation\n{transcript}\n\n"
            f"# Relevant knowledge\n{refs}",
            "store": False,
            "text": {"format": {"type": "json_schema", "name": "grades", "schema": SCHEMA}},
        }
    )
    usage.add(response.get("usage"))
    results = json.loads(output_text(response))["results"]
    graded = {r["id"]: (r["met"], r["reason"]) for r in results}
    return {cid: graded.get(cid, (False, "not graded")) for cid in items}
