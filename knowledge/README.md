# knowledge

The knowledge base for Balu, written by a certified dog-training consultant: symptoms, exercises, breed groups, breeds, the four instincts and general topics. The texts are German (ADR-000); file names are English.

| File | Content | Entries | Excel sheet |
| --- | --- | --- | --- |
| `symptoms.md` | Behaviours owners describe: quick diagnosis, the dog's view per instinct, first aid | 20 | Symptome |
| `exercises.md` | Training exercises with instructions, background and the dog's view | 11 | Erziehung |
| `breed-groups.md` | Breed groups with their share of each instinct in percent | 17 | Instinktveranlagung |
| `breeds.md` | Breeds with alternative names, country of origin and group code | 503 | Rassen |
| `instincts.md` | The four instincts | 4 | Instinkte |
| `general.md` | General topics from the dog's view | 6 | Allgemein |

Each entry is a level-2 heading, each field a level-3 heading; empty fields are left out. Keywords from the Excel columns `tags_*` follow their text as `Stichworte: …`. The whole base is about 215 KB, roughly 55,000 to 65,000 tokens; `breeds.md` accounts for about a seventh.

## Origin

Converted in story 0.4 (#9) from `data/dogbot_content.xlsx` in [kemperfekt/dogbot-data](https://github.com/kemperfekt/dogbot-data) at tag `v2-final` (SHA-256 `2001a5114b08785e91c22de1a12a6892a742dc23baaf459fadf1a41b328009f3`) with

```bash
uv run python tools/convert_knowledge.py <path/to/dogbot_content.xlsx>
```

The conversion repairs two flaws of the workbook:

- **Group codes as text.** Excel stored codes such as `1.2` as dates (`2025-02-01`); the script turns them back into codes.
- **First aid for every symptom.** Ten symptoms had no first aid. Their texts come from `tools/knowledge_first_aid.toml` and are built only from the exercises in `exercises.md`.

From now on these Markdown files are the source; change them directly. Tests in `tests/test_convert_knowledge.py` check the entry counts, that no date value is left, that every symptom has first aid and that every breed belongs to a known group. Every change to the knowledge base is measured on the test set (ADR-005).
