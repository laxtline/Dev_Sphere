# Importing the original exercises

Use `originals/questions.json` (array) or `originals/questions.jsonl` (one record per line).
These records are reusable original material. Keep `catalogs/source_catalog.*` as external references.

| Target field | Pack field | Meaning |
|---|---|---|
| External ID | id | Stable pack identifier |
| URL slug | slug | Human-readable identifier |
| Title | title | Display title |
| Description / prompt | statement | Original exercise specification |
| Category | topic | Numbered topic group |
| Difficulty | difficulty | Pack author's suggested level |
| Starter signature | signature | Function contract; arguments are positional |
| Examples | examples | Array of args + expected objects |
| Test cases | tests | JSON-compatible args + expected objects |
| Reference answer | solution | Complete self-contained Python function with imports |
| Hint | hint | Short direction |
| Complexity | complexity | Complexity of the provided reference answer |
| Content license | license | CC0-1.0 for original records |

An example test `{"args": [[12,7,9],5], "expected":33}` means call `solve([12,7,9],5)` and compare the returned value with 33.
Tests use function-call inputs. If a target requires stdin/stdout programs, add a site-specific wrapper that parses JSON
and serializes the returned result. Strings, booleans, integers, lists, dictionaries, and null have their normal JSON meanings.
Do not stringify nested lists or dictionaries unless the destination explicitly requires it.

The flat original CSV contains statement and metadata fields; use JSON/JSONL to preserve solutions and nested tests.
The source catalog CSV/JSON includes `statement_included:false`, `source`, `url`, `kind` and `title_origin`.
An `exercise_heading` is a source page heading, not a full exercise statement.
Question counts exclude `category`, `section`, and `source_index` records. Coverage for LeetCode is zero questions.

The destination site's exact importer is unknown, so these are portable generic formats. No upload to a destination site has been performed.


## All 404 questions including the supplied PDF

Import `combined/questions.json` or `.jsonl` for one unified list. Filter `record_origin`:
`original` gives the 160 new exercises; `supplied_pdf` gives the 244 extracted PDF records.
For original questions, executable reference code is in `solution` and tests are in `tests`.
For PDF questions, supplied prose/code is in `answer_text`; `tests` is empty and `answer_verification`
states that answers have not been independently validated. Do not execute extracted answer text as a Python module.
Use `source_question_number`, `source_page_start`, `source_page_end`, `source_file` and `source_sha256` for provenance.
The combined CSV includes answer_text and solution columns; nested tests remain in JSON/JSONL.
The PDF's source rights are unchanged; no new CC0 license is assigned to supplied content.
