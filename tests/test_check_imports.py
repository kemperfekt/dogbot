from tools.check_imports import dependency_names, imported_modules, main, violations


def test_reads_absolute_imports_only() -> None:
    source = "import json, os.path\nfrom openai import OpenAI\nfrom . import knowledge\n"
    assert imported_modules(source) == {"json", "os", "openai"}


def test_allows_stdlib_own_package_and_approved_packages() -> None:
    assert violations({"json", "urllib", "dogbot", "openai", "__future__"}) == []


def test_rejects_agent_and_state_machine_libraries_and_unknown_packages() -> None:
    assert violations({"langgraph", "transitions", "requests"}) == [
        "langgraph: agent or state-machine library (ADR-002)",
        "requests: not approved",
        "transitions: agent or state-machine library (ADR-002)",
    ]


def test_reads_runtime_dependencies_from_pyproject() -> None:
    text = '[project]\ndependencies = ["openai>=2", "LangChain-Core ; python_version>\'3\'"]\n'
    assert dependency_names(text) == {"openai", "langchain_core"}
    assert violations(dependency_names(text)) == ["langchain_core: not approved"]


def test_application_follows_the_rule() -> None:
    assert main() == 0
