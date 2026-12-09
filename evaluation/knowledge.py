"""Knowledge entries for the grader; the full text for Balu lives in `dogbot.knowledge`."""

import re
from pathlib import Path

from dogbot.knowledge import KNOWLEDGE, read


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
