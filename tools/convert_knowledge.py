"""Convert the V2 knowledge base from Excel into versioned Markdown (story 0.4).

Usage: uv run python tools/convert_knowledge.py <path/to/dogbot_content.xlsx>

The source is ``data/dogbot_content.xlsx`` in kemperfekt/dogbot-data at tag
``v2-final``. The script writes one Markdown file per sheet into
``knowledge/``. It repairs two flaws of the workbook: group codes such as
``1.2`` that Excel stored as dates, and symptoms without first aid, which it
fills from ``tools/knowledge_first_aid.toml``. It fails if a date value or an
empty first-aid field would reach the output.
"""

from __future__ import annotations

import datetime
import re
import sys
import tomllib
from pathlib import Path

from openpyxl import load_workbook

KNOWLEDGE_DIR = Path("knowledge")
FIRST_AID_FILE = Path("tools/knowledge_first_aid.toml")
HEADER = (
    "<!-- Converted by tools/convert_knowledge.py from dogbot_content.xlsx "
    "(kemperfekt/dogbot-data, tag v2-final). Texts in German. -->"
)
INSTINCTS = ("jagdinstinkt", "rudelinstinkt", "territorialinstinkt", "sexualinstinkt")
INSTINCT_NAMES = {
    "jagdinstinkt": "Jagdinstinkt",
    "rudelinstinkt": "Rudelinstinkt",
    "territorialinstinkt": "Territorialinstinkt",
    "sexualinstinkt": "Sexualinstinkt",
}

Row = dict[str, object]


class ConversionError(ValueError):
    """The workbook cannot be converted without losing or corrupting content."""


def group_code(value: object) -> str:
    """Return a breed-group code as text.

    Excel turned codes like ``1.2`` into dates (``2025-02-01``): the day holds
    the main group, the month the subgroup. Plain numbers stay numbers.
    """
    if isinstance(value, datetime.datetime | datetime.date):
        return f"{value.day}.{value.month}"
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    code = str(value).strip()
    if not re.fullmatch(r"\d+(\.\d+)?", code):
        raise ConversionError(f"unexpected group code: {value!r}")
    return code


def clean(value: object) -> str:
    """Return cell text with trailing spaces and surplus blank lines removed."""
    if value is None:
        return ""
    if isinstance(value, datetime.datetime | datetime.date | datetime.time):
        raise ConversionError(f"date value in a text field: {value!r}")
    lines = [line.rstrip() for line in str(value).replace("\xa0", " ").strip().splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines))


def name(value: object) -> str:
    """Return a heading: one line, words split by a hyphen and line break joined."""
    return " ".join(re.sub(r"-\n\s*", "", clean(value)).split())


def sheet_rows(workbook, sheet: str) -> list[Row]:
    """Return the non-empty rows of a sheet as dicts keyed by column header."""
    rows = workbook[sheet].iter_rows(values_only=True)
    header = [str(h).strip() if h is not None else None for h in next(rows)]
    result = []
    for row in rows:
        record = {h: v for h, v in zip(header, row, strict=False) if h is not None}
        if any(v is not None and str(v).strip() for v in record.values()):
            result.append(record)
    return result


def section(title: str, text: str, tags: str = "") -> list[str]:
    """Return a level-3 section, or nothing if the text is empty."""
    if not text:
        return []
    lines = [f"### {title}", "", text, ""]
    if tags:
        lines += [f"Stichworte: {tags}", ""]
    return lines


def bullets(value: object) -> str:
    """Render a cell with one item per line as a Markdown list."""
    items = []
    for line in clean(value).splitlines():
        line = line.strip()
        if line.startswith("-"):
            items.append(f"  - {line.lstrip('- ').strip()}")
        elif line:
            items.append(f"- {line}")
    return "\n".join(items)


def document(title: str, intro: str, body: list[str]) -> str:
    text = "\n".join([HEADER, "", f"# {title}", "", intro, "", *body]).rstrip()
    return re.sub(r"\n{3,}", "\n\n", text) + "\n"


def render_symptoms(rows: list[Row], first_aid: dict[str, dict[str, str]]) -> str:
    body: list[str] = []
    used: set[str] = set()
    for row in rows:
        title = name(row["symptom_name"])
        aid, aid_tags = clean(row.get("erste_hilfe")), clean(row.get("tags_erste_hilfe"))
        if not aid:
            if title not in first_aid:
                raise ConversionError(f"no first aid for symptom: {title}")
            aid, aid_tags = first_aid[title]["text"].strip(), first_aid[title].get("tags", "")
            used.add(title)
        body += [f"## {title}", ""]
        quick, quick_tags = (
            clean(row.get("schnelldiagnose")),
            clean(row.get("tags_schnelldiagnose")),
        )
        body += section("Schnelldiagnose", quick, quick_tags)
        for instinct in INSTINCTS:
            body += section(
                f"Hundeperspektive: {INSTINCT_NAMES[instinct]}",
                clean(row.get(f"hundeperspektive_{instinct}")),
                clean(row.get(f"tags_hundeperspektive_{instinct}")),
            )
        body += section("Erste Hilfe", aid, aid_tags)
    if unused := sorted(set(first_aid) - used):
        raise ConversionError(f"first aid for unknown or already covered symptoms: {unused}")
    intro = (
        "Verhaltensweisen, die Halter schildern: Schnelldiagnose, Balus Sicht je Instinkt "
        "und eine Erste Hilfe für den Alltag."
    )
    return document("Symptome", intro, body)


def render_exercises(rows: list[Row]) -> str:
    body: list[str] = []
    for row in rows:
        body += [f"## {name(row['erziehungsaufgabe'])}", ""]
        body += [f"Relevante Instinkte: {name(row.get('relevante_instinkte'))}", ""]
        body += section("Anleitung", clean(row.get("anleitung")))
        body += section("Hintergrund", clean(row.get("hintergrund")))
        body += section("Hundeperspektive", clean(row.get("hundeperspektive")))
    intro = "Erziehungsaufgaben mit Anleitung, Hintergrund und Balus Sicht."
    return document("Übungen", intro, body)


def render_groups(rows: list[Row]) -> str:
    body: list[str] = []
    for row in rows:
        code = group_code(row["gruppen_code"])
        main, group = name(row["uebergruppe"]), name(row["gruppe"])
        title = main if main == group else f"{main}: {group}"
        shares = ", ".join(f"{INSTINCT_NAMES[i]} {int(str(row[i]))}" for i in INSTINCTS)
        body += [f"## {code} {title}", ""]
        body += [f"Gruppencode: {code}", f"Instinktveranlagung in Prozent: {shares}", ""]
        body += section("Funktion", bullets(row.get("funktion")))
        body += section("Merkmale", bullets(row.get("merkmale")))
        body += section("Rassevertreter", name(row.get("rassevertreter")))
        body += section("Rassenbeispiele", bullets(row.get("rassenbeispiele")))
        body += section("Erziehungsanforderung", bullets(row.get("erziehungsanforderung")))
        body += section("Hundeperspektive", clean(row.get("hundeperspektive")))
    intro = (
        "Rassegruppen mit ihrer Veranlagung zu den vier Instinkten. "
        "Die Rassen stehen in `breeds.md`."
    )
    return document("Rassegruppen", intro, body)


def render_breeds(rows: list[Row]) -> str:
    def cell(value: object) -> str:
        return name(value).replace("|", "/")

    body = [
        "| Rasse | Alternative Namen | Ursprungsland | Gruppencode |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        names = (cell(row.get(k)) for k in ("rassename", "alternative_namen", "ursprungsland"))
        body.append(f"| {' | '.join(names)} | {group_code(row['gruppen_code'])} |")
    return document("Rassen", "Hunderassen mit ihrer Rassegruppe (siehe `breed-groups.md`).", body)


def render_topics(rows: list[Row], title: str, intro: str) -> str:
    body: list[str] = []
    for row in rows:
        topic, description, perspective = (clean(v) for v in list(row.values())[:3])
        body += [f"## {name(topic)}", ""]
        body += section("Beschreibung", description)
        body += section("Hundeperspektive", perspective)
    return document(title, intro, body)


def convert(workbook, first_aid: dict[str, dict[str, str]]) -> dict[str, str]:
    """Return the Markdown files of the knowledge base, keyed by file name."""
    files = {
        "instincts.md": render_topics(
            sheet_rows(workbook, "Instinkte"),
            "Instinkte",
            "Die vier Instinkte, mit denen Balu Verhalten erklärt.",
        ),
        "general.md": render_topics(
            sheet_rows(workbook, "Allgemein"), "Allgemein", "Grundlagen aus Balus Sicht."
        ),
        "symptoms.md": render_symptoms(sheet_rows(workbook, "Symptome"), first_aid),
        "exercises.md": render_exercises(sheet_rows(workbook, "Erziehung")),
        "breed-groups.md": render_groups(sheet_rows(workbook, "Instinktveranlagung")),
        "breeds.md": render_breeds(sheet_rows(workbook, "Rassen")),
    }
    for file, text in files.items():
        if re.search(r"\b\d{4}-\d{2}-\d{2}\b", text):
            raise ConversionError(f"date value in {file}")
    return files


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    workbook = load_workbook(argv[1], read_only=True, data_only=True)
    first_aid = tomllib.loads(FIRST_AID_FILE.read_text(encoding="utf-8"))
    for file, text in convert(workbook, first_aid).items():
        (KNOWLEDGE_DIR / file).write_text(text, encoding="utf-8")
        print(f"wrote {KNOWLEDGE_DIR / file}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
