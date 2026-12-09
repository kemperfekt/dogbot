"""Knowledge tools of spike 2.1 (#14); the model calls run only in the spike workflow."""

from evaluation.spike_knowledge import knowledge, prompts


def test_entries_cover_all_level_two_headings() -> None:
    assert len(knowledge.entries()) == 20 + 11 + 17 + 4 + 6


def test_read_entries_returns_text_and_marks_unknown_ids() -> None:
    text = knowledge.read_entries(["instincts.md#Jagdinstinkt", "instincts.md#Fehlt"])
    assert text.startswith("## Jagdinstinkt")
    assert "Unbekannter Eintrag: instincts.md#Fehlt" in text


def test_find_breed_matches_alternative_names_and_links_the_group() -> None:
    result = knowledge.find_breed("aussie")
    assert "Australian Shepherd" in result
    assert "breed-groups.md#1.1 Hirtenhunde: Hütehunde" in result
    assert knowledge.find_breed("Einhornhund").startswith("Keine Rasse gefunden")


def test_variants_differ_only_in_how_knowledge_is_given() -> None:
    context = prompts.balu_instructions("context")
    tool = prompts.balu_instructions("tool")
    assert context.startswith(prompts.BALU) and tool.startswith(prompts.BALU)
    assert "## Jagdinstinkt" in context and "## Jagdinstinkt" not in tool
    assert "- instincts.md#Jagdinstinkt" in tool


def test_call_tool_dispatches_by_name() -> None:
    assert "Border Collie" in knowledge.call_tool("rasse_finden", {"name": "Border"})
    assert knowledge.call_tool("unbekannt", {}).startswith("Unbekanntes Werkzeug")
