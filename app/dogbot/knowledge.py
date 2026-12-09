"""The knowledge base as one text for Balu's context (ADR-009)."""

import re
from pathlib import Path

# Repository root / knowledge; the container image keeps this layout (story 5).
KNOWLEDGE = Path(__file__).resolve().parents[2] / "knowledge"
FILES = [
    "instincts.md",
    "symptoms.md",
    "exercises.md",
    "breed-groups.md",
    "general.md",
    "breeds.md",
]
COMMENT = re.compile(r"^<!--.*-->\n", flags=re.MULTILINE)


def read(file: str, root: Path = KNOWLEDGE) -> str:
    return COMMENT.sub("", (root / file).read_text(encoding="utf-8")).strip()


def full_text(root: Path = KNOWLEDGE) -> str:
    return "\n\n".join(read(f, root) for f in FILES)
