"""Fail if a workflow references an action by tag or branch instead of a commit SHA.

Agents merge on green checks, so a moved tag must not change what runs in CI
(fruehlux ADR-0016). Local actions (``./...``) and Docker images with a
digest are allowed. The version belongs in a comment after the SHA.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

USES = re.compile(r"^\s*(?:-\s*)?uses:\s*['\"]?([^\s'\"#]+)")
PINNED = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")


def unpinned(text: str) -> list[tuple[int, str]]:
    """Return (line number, reference) for every action not pinned to a SHA."""
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = USES.match(line)
        if not match:
            continue
        ref = match.group(1)
        if ref.startswith("./") or (ref.startswith("docker://") and "@sha256:" in ref):
            continue
        if not PINNED.match(ref):
            found.append((number, ref))
    return found


def main() -> int:
    failures = 0
    for path in sorted(Path(".github/workflows").glob("*.y*ml")):
        for number, ref in unpinned(path.read_text(encoding="utf-8")):
            print(f"{path}:{number}: {ref} is not pinned to a full commit SHA")
            failures += 1
    if failures:
        return 1
    print("All actions are pinned to commit SHAs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
