"""Alarm if a commit reached ``main`` without a merged pull request.

A private repository on the free plan has no branch protection, so nothing
stops a direct push to ``main``. Philipp merges every pull request; this check
detects a push that bypassed that and fails, which notifies him and opens an
issue (workflow *Main guard*). It detects, it does not prevent.

Input: a JSON object mapping each pushed commit SHA to the pull requests
GitHub associates with it (``GET /repos/{repo}/commits/{sha}/pulls``).
"""

from __future__ import annotations

import json
import sys


def commits_without_merged_pr(associations: dict[str, list[dict]]) -> list[str]:
    """Return the SHAs that no merged pull request contains."""
    return [
        sha
        for sha, pulls in associations.items()
        if not any(pull.get("merged_at") for pull in pulls)
    ]


def main() -> int:
    associations = json.load(sys.stdin)
    bypassed = commits_without_merged_pr(associations)
    for sha in bypassed:
        print(f"{sha} reached main without a merged pull request")
    if bypassed:
        return 1
    print(f"All {len(associations)} commit(s) on main came from merged pull requests.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
