"""The knowledge base as one text for the context (ADR-009) and for the grader."""

import re
from pathlib import Path

KNOWLEDGE = Path("knowledge")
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


def entry(ref: str, root: Path = KNOWLEDGE) -> str:
    """Text of `file` or of the level-2 entry `file#heading`."""
    file, _, heading = ref.partition("#")
    text = read(file, root)
    if not heading:
        return text
    for part in re.split(r"^## ", text, flags=re.MULTILINE)[1:]:
        if part.split("\n", 1)[0].strip() == heading:
            return "## " + part.strip()
    raise KeyError(ref)
