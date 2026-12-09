"""Fail if `app/dogbot` imports anything but the standard library and approved packages.

Enforces ADR-002 (the model leads the conversation): agent frameworks and state-machine
libraries must not enter the application (fruehlux ADR-0016 §3.3, story 2.3). Approved
are the OpenAI SDK (ADR-008) and the web framework of the chat API (story 2.4);
adding a package to `APPROVED` needs Philipp's review. The same rule applies to the
runtime dependencies in `pyproject.toml`.
"""

from __future__ import annotations

import ast
import re
import sys
import tomllib
from pathlib import Path

APP = Path("app/dogbot")
PYPROJECT = Path("pyproject.toml")
OWN = "dogbot"
APPROVED = {"openai", "starlette", "uvicorn"}
# Named so the error explains why; anything else unapproved fails too.
FORBIDDEN = {
    "agents",  # OpenAI Agents SDK
    "autogen",
    "crewai",
    "dspy",
    "haystack",
    "langchain",
    "langgraph",
    "llama_index",
    "pydantic_ai",
    "semantic_kernel",
    "smolagents",
    "statemachine",
    "transitions",
}


def imported_modules(source: str) -> set[str]:
    """Top-level names of absolute imports; relative imports stay inside the package."""
    names: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names


def violations(modules: set[str]) -> list[str]:
    allowed = set(sys.stdlib_module_names) | APPROVED | {OWN, "__future__"}
    reason = {name: "agent or state-machine library (ADR-002)" for name in FORBIDDEN}
    return sorted(f"{name}: {reason.get(name, 'not approved')}" for name in modules - allowed)


def dependency_names(pyproject: str) -> set[str]:
    deps = tomllib.loads(pyproject).get("project", {}).get("dependencies", [])
    return {re.split(r"[\s<>=!~;\[]", dep, maxsplit=1)[0].lower().replace("-", "_") for dep in deps}


def main() -> int:
    errors = [
        f"{path}: {problem}"
        for path in sorted(APP.rglob("*.py"))
        for problem in violations(imported_modules(path.read_text(encoding="utf-8")))
    ]
    errors += [f"{PYPROJECT}: {p}" for p in violations(dependency_names(PYPROJECT.read_text()))]
    for error in errors:
        print(error)
    if errors:
        print("Only the standard library and APPROVED packages may be used in app/dogbot.")
    if not errors:
        print("app/dogbot uses only the standard library and approved packages.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
