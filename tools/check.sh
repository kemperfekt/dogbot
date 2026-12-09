#!/usr/bin/env bash
# Runs the same checks locally, in the pre-commit hook and in CI.
#
# Usage: tools/check.sh [revision-range]
# The commit hygiene check covers the given range, by default origin/main..HEAD
# when origin/main exists. Secret scanning (gitleaks) runs in CI only; the
# dependency scan needs Trivy (tools/install_tools.sh) and is skipped locally
# without it.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== Lint (ruff)"
uv run ruff check .

echo "== Format (ruff)"
uv run ruff format --check .

echo "== Tests (pytest)"
uv run pytest -q

echo "== File size (300 lines)"
python3 tools/check_file_size.py

echo "== Import rule (ADR-002)"
python3 tools/check_imports.py

echo "== Action pins (commit SHA)"
python3 tools/check_action_pins.py

echo "== Dependency scan (Trivy)"
python3 tools/check_dependency_scan.py

range="${1:-}"
if [ -z "$range" ] && git rev-parse --verify --quiet origin/main >/dev/null; then
  range="origin/main..HEAD"
fi
if [ -n "$range" ]; then
  echo "== Commit hygiene ($range)"
  python3 tools/check_commit_hygiene.py "$range"
fi
