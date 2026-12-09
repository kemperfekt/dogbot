"""Knowledge base access for spike 2.1: full text (variant A) or tools (variant B)."""

import re
from pathlib import Path

KNOWLEDGE = Path("knowledge")
ENTRY_FILES = ["instincts.md", "symptoms.md", "exercises.md", "breed-groups.md", "general.md"]
BREEDS = "breeds.md"
COMMENT = re.compile(r"^<!--.*-->\n", flags=re.MULTILINE)


def read(file: str, root: Path = KNOWLEDGE) -> str:
    return COMMENT.sub("", (root / file).read_text(encoding="utf-8")).strip()


def full_text(root: Path = KNOWLEDGE) -> str:
    return "\n\n".join(read(f, root) for f in [*ENTRY_FILES, BREEDS])


def entries(root: Path = KNOWLEDGE) -> dict[str, str]:
    """Map `file#heading` to the text of each level-2 entry."""
    result = {}
    for file in ENTRY_FILES:
        parts = re.split(r"^## ", read(file, root), flags=re.MULTILINE)
        for part in parts[1:]:
            heading = part.split("\n", 1)[0].strip()
            result[f"{file}#{heading}"] = "## " + part.strip()
    return result


def catalog(root: Path = KNOWLEDGE) -> str:
    return "\n".join(f"- {key}" for key in entries(root))


def read_entries(ids: list[str], root: Path = KNOWLEDGE) -> str:
    known = entries(root)
    return "\n\n".join(known.get(i, f"Unbekannter Eintrag: {i}") for i in ids)


def breed_rows(root: Path = KNOWLEDGE) -> list[list[str]]:
    rows = []
    for line in read(BREEDS, root).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 4 and cells[0] not in ("Rasse", "---"):
            rows.append(cells)
    return rows


def find_breed(name: str, root: Path = KNOWLEDGE) -> str:
    """Breeds whose name or alternative name contains `name`, with their group entry."""
    groups = {
        key.split("#", 1)[1].split(" ", 1)[0]: key
        for key in entries(root)
        if key.startswith("breed-groups.md#")
    }
    query = name.casefold().strip()
    hits = [r for r in breed_rows(root) if query and query in f"{r[0]} {r[1]}".casefold()]
    if not hits:
        return f"Keine Rasse gefunden für: {name}"
    lines = []
    for breed, alt, country, code in hits[:5]:
        group = groups.get(code, f"Gruppencode {code}")
        lines.append(f"{breed} ({alt}, {country}): Rassegruppe {group}")
    return "\n".join(lines)


TOOLS = [
    {
        "type": "function",
        "name": "wissen_lesen",
        "description": "Liest Einträge der Wissensbasis im Volltext (IDs aus dem Katalog).",
        "parameters": {
            "type": "object",
            "properties": {"eintraege": {"type": "array", "items": {"type": "string"}}},
            "required": ["eintraege"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "rasse_finden",
        "description": "Findet eine Hunderasse (auch Teilname) und ihre Rassegruppe.",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string"}},
            "required": ["name"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]


def call_tool(name: str, arguments: dict, root: Path = KNOWLEDGE) -> str:
    if name == "wissen_lesen":
        return read_entries(arguments.get("eintraege", []), root)
    if name == "rasse_finden":
        return find_breed(arguments.get("name", ""), root)
    return f"Unbekanntes Werkzeug: {name}"
