import datetime
import re
from pathlib import Path

import pytest
from openpyxl import Workbook

from tools.convert_knowledge import ConversionError, clean, convert, group_code

KNOWLEDGE = Path("knowledge")


def entries(file: str) -> dict[str, str]:
    """Split a knowledge file into its level-2 sections, keyed by heading."""
    text = (KNOWLEDGE / file).read_text(encoding="utf-8")
    parts = re.split(r"^## (.+)$", text, flags=re.MULTILINE)[1:]
    return dict(zip(parts[::2], parts[1::2], strict=True))


def test_group_code_turns_excel_dates_back_into_codes() -> None:
    assert group_code(datetime.datetime(2025, 2, 1)) == "1.2"
    assert group_code(datetime.datetime(2025, 4, 3)) == "3.4"
    assert group_code(5) == "5"
    assert group_code("1.1") == "1.1"
    with pytest.raises(ConversionError):
        group_code("Hütehunde")


def test_clean_rejects_dates_and_tidies_text() -> None:
    assert clean("  Zeile \n\n\n\nnoch eine  ") == "Zeile\n\nnoch eine"
    with pytest.raises(ConversionError):
        clean(datetime.date(2025, 1, 1))


def small_workbook(first_aid: str | None) -> Workbook:
    wb = Workbook()
    wb.active.title = "Instinkte"
    sheets = {
        "Instinkte": [
            ("instinkt", "beschreibung", "hundesperspektive"),
            ("Jagdinstinkt", "B", "H"),
        ],
        "Allgemein": [("thema", "beschreibung", "hundeperspektive"), ("Hund", "B", "H")],
        "Symptome": [
            ("symptom_name", "schnelldiagnose", "erste_hilfe", "tags_erste_hilfe"),
            ("Warum bellt er?", "Weil.", first_aid, None),
            (None, None, None, None),
        ],
        "Erziehung": [("erziehungsaufgabe", "anleitung", "relevante_instinkte"), ("Box", "A", "J")],
        "Instinktveranlagung": [
            ("gruppen_code", "uebergruppe", "gruppe", "funktion")
            + ("jagdinstinkt", "territorialinstinkt", "rudelinstinkt", "sexualinstinkt"),
            (
                datetime.datetime(2025, 2, 1),
                "Hirtenhunde",
                "Treibhunde",
                "Vieh\n- Hof",
                38,
                38,
                12,
                12,
            ),
        ],
        "Rassen": [
            ("rassename", "alternative_namen", "ursprungsland", "gruppen_code"),
            ("Corgi", None, "Wales", "1.2"),
        ],
    }
    for title, rows in sheets.items():
        ws = wb[title] if title in wb.sheetnames else wb.create_sheet(title)
        for row in rows:
            ws.append(row)
    return wb


def test_convert_fills_missing_first_aid_from_additions() -> None:
    files = convert(small_workbook(None), {"Warum bellt er?": {"text": "Tür zu.", "tags": "Box"}})
    assert "### Erste Hilfe\n\nTür zu.\n\nStichworte: Box" in files["symptoms.md"]
    assert "## 1.2 Hirtenhunde: Treibhunde" in files["breed-groups.md"]
    assert "  - Hof" in files["breed-groups.md"]
    assert "| Corgi |  | Wales | 1.2 |" in files["breeds.md"]


def test_convert_fails_without_first_aid() -> None:
    with pytest.raises(ConversionError, match="no first aid"):
        convert(small_workbook(None), {})


def test_convert_fails_on_unused_addition() -> None:
    with pytest.raises(ConversionError, match="already covered"):
        convert(small_workbook("Ruhe."), {"Warum bellt er?": {"text": "Tür zu."}})


# Definition of Done of story 0.4, checked on the committed knowledge base.


def test_knowledge_base_has_expected_entries() -> None:
    assert len(entries("symptoms.md")) == 20
    assert len(entries("exercises.md")) == 11
    assert len(entries("breed-groups.md")) == 17
    assert len(entries("instincts.md")) == 4


def test_every_symptom_has_first_aid() -> None:
    for title, body in entries("symptoms.md").items():
        match = re.search(r"^### Erste Hilfe\n\n(.+)$", body, flags=re.MULTILINE)
        assert match and match.group(1).strip(), f"no first aid: {title}"


def test_knowledge_base_has_no_date_values() -> None:
    for file in set(KNOWLEDGE.glob("*.md")) - {KNOWLEDGE / "README.md"}:
        text = file.read_text(encoding="utf-8")
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b|\d{2}:\d{2}:\d{2}", text), file


def test_every_breed_belongs_to_a_known_group() -> None:
    codes = {title.split()[0] for title in entries("breed-groups.md")}
    lines = (KNOWLEDGE / "breeds.md").read_text(encoding="utf-8").splitlines()
    rows = [line for line in lines if line.startswith("| ") and not line.startswith("| ---")][1:]
    breed_codes = {row.rstrip(" |").rsplit("| ", 1)[1] for row in rows}
    assert len(rows) == 503
    assert breed_codes == codes
