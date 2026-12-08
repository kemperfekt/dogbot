"""Scan the dependencies for known high or critical vulnerabilities.

Trivy reads ``uv.lock``, including development dependencies, because they
run in CI too. Trivy is installed pinned and checksum-verified by
``tools/install_tools.sh``. In CI a missing Trivy is an error; locally the
scan is skipped with a notice, and CI stays the binding control.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys


def trivy_command(target: str) -> list[str]:
    return [
        "trivy",
        "fs",
        "--scanners",
        "vuln",
        "--severity",
        "HIGH,CRITICAL",
        "--include-dev-deps",
        "--skip-dirs",
        ".venv",
        "--exit-code",
        "1",
        "--no-progress",
        "--quiet",
        target,
    ]


def main() -> int:
    if shutil.which("trivy") is None:
        if os.environ.get("CI"):
            print("trivy is not installed; run tools/install_tools.sh")
            return 1
        print("Skipped: trivy is not installed (tools/install_tools.sh). CI runs the scan.")
        return 0
    return subprocess.run(trivy_command(".")).returncode


if __name__ == "__main__":
    sys.exit(main())
