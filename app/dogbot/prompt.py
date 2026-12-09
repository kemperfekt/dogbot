"""Balu's system prompt (story 2.2, #15): a versioned German text in `balu.md`.

Philipp approves every change to it; every change is measured on the test set (ADR-005).
"""

from importlib.resources import files

NAME = "balu-v6"


def system_prompt() -> str:
    return files(__package__).joinpath("balu.md").read_text(encoding="utf-8").strip()
