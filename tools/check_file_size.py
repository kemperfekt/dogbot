"""Fail if a tracked source file is longer than 300 lines.

Large files are an early sign of architecture erosion (fruehlux ADR-0016,
from Klarflux D1). A file may exceed the limit only if it is listed in
``tools/file-size-exceptions.txt`` with a reason.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

LIMIT = 300
SUFFIXES = (".py", ".sh")
EXCEPTIONS_FILE = Path("tools/file-size-exceptions.txt")


def read_exceptions(text: str) -> dict[str, str]:
    """Parse ``path  # reason`` lines; a missing reason is an error."""
    exceptions: dict[str, str] = {}
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        path, _, reason = line.partition("#")
        if not reason.strip():
            raise ValueError(f"{EXCEPTIONS_FILE}:{number}: exception without a reason: {line}")
        exceptions[path.strip()] = reason.strip()
    return exceptions


def too_long(files: dict[str, int], exceptions: dict[str, str]) -> list[str]:
    """Return the files above the limit that are not listed as exceptions."""
    return sorted(p for p, n in files.items() if n > LIMIT and p not in exceptions)


def tracked_source_files() -> dict[str, int]:
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout
    counts: dict[str, int] = {}
    for path in out.splitlines():
        if path.endswith(SUFFIXES) and Path(path).is_file():
            counts[path] = len(Path(path).read_text(encoding="utf-8").splitlines())
    return counts


def main() -> int:
    text = EXCEPTIONS_FILE.read_text(encoding="utf-8") if EXCEPTIONS_FILE.exists() else ""
    try:
        exceptions = read_exceptions(text)
    except ValueError as error:
        print(error)
        return 1
    files = tracked_source_files()
    offenders = too_long(files, exceptions)
    for path in offenders:
        print(f"{path}: {files[path]} lines (limit {LIMIT}); split it or list it in")
        print(f"  {EXCEPTIONS_FILE} with a reason")
    if offenders:
        return 1
    print(f"All source files are within {LIMIT} lines.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
