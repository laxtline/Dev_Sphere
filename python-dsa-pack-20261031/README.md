# Python + DSA portable practice pack

Updated: 1 November 2026. Website catalog captured: 31 October 2026. Python 3.10+; koi third-party dependency nahi.

## Shuru kaise karein

1. ZIP ko extract karein.
2. `START_HERE.html` double-click karein. Offline search, topic filters, source links aur pattern previews available hain.
3. Star patterns ke liye `STAR_PATTERNS.md` ya plain-text `STAR_PATTERNS.txt` kholein. HTML viewer mein “Star patterns” button bhi hai.
4. Practice ke liye `starter_files/` mein solve function complete karein.
5. Terminal mein extracted folder se `python run_tests.py --student --id PYDSA-001` chalayein.
6. Reference solutions verify karne ke liye `python run_tests.py` chalayein.

## Is pack mein kya hai

- 160 original Python/DSA exercises, har ek ke saath prompt, examples, hint, complexity, Python starter, reference solution aur explicit tests.
- 50 star-pattern exercises: solid/hollow triangles, pyramids, diamonds, squares, rectangles, rhombuses, hourglasses, butterflies, arrows, circles, letter shapes, diagonals, checkerboards and crosses.
- 5 extra number-pattern exercises.
- 489 tests; reference solution validation is saved in `validation/test_results.json`.
- 955 third-party question-title records, plus category and supplied-index links; source catalog totals 997 records.
- JSON, JSONL aur CSV exports for migration to another site.

## Sab websites ke saare questions hain?

Nahi. Yeh complete website dump nahi hai. Source question statements/solutions ki bulk copy include nahi hai.
HackerRank ke public Python domain ke 115/115 metadata records captured hain. PYnative ke 791 heading records
29 Python exercise pages se hain; kuch headings/tasks capture se miss ho sakte hain. GFG Python index se 49 question links hain,
aur pattern article ke 2 section links hain. LeetCode ne HTTP 403 return kiya: uska sirf original problemset link hai, questions nahi.
`catalogs/coverage.json` aur `catalogs/acquisition_log.json` exact scope dikhate hain. “All possible star patterns” finite list nahi hai;
50 common star exercises yahan independently authored hain.

## Dusri site mein import

- `originals/questions.json`: one JSON array, full original prompt + examples + tests + Python solution + metadata.
- `originals/questions.jsonl`: one complete original question per line; bulk imports ke liye convenient.
- `originals/questions.csv`: prompt aur metadata; nested examples/tests/solution code is flat CSV mein nahi hai.
- `catalogs/source_catalog.*`: third-party titles/URLs only. Inko apni owned question statements ke roop mein import na karein.
- `IMPORT_GUIDE.md` has field mappings and a complete small example.

## Topic coverage

Python basics; number algorithms; strings; lists/matrices; dictionaries/sets; exceptions, generators, closures,
decorators, OOP, JSON/CSV text parsing, dates and regular expressions; binary search/sorting; stacks/queues/linked lists/LRU;
binary trees; BFS, components, topological sort, islands, Dijkstra, bipartite graphs and spanning trees;
dynamic programming; backtracking; star and number patterns.

## Study notes

The JSON test arguments are positional parameters for `solve`; return the expected result instead of printing.
JSON `null` maps to Python `None`. Pattern results are lists of lines and whitespace matters.
Algorithm complexity generally counts arithmetic operations; Python big integers can have additional bit costs.
Use small learning inputs for recursive and exponential tasks. Recursive tree/list demonstrations are not intended
to bypass Python recursion limits. Tests cover examples and edge cases but are not a proof of correctness.
The viewer displays solutions and previews; Python tests run locally from a terminal. Local browser progress is best effort;
use Export progress to keep a separate copy.

## Reuse and source rights

Original material in `originals/`, `solutions/`, `starter_files/`, pattern galleries and pack tooling is CC0-1.0.
You can adapt and publish this original material under the CC0 terms. Third-party title/link metadata retains its
source attribution and is excluded from that dedication; it does not grant rights to republish source questions.
See `CONTENT_LICENSE.md`. No credentials, cookies, account exports or paywalled content are included.

## Supplied sources

- [HackerRank Python](https://www.hackerrank.com/domains/python)
- [PYnative exercises](https://pynative.com/python-exercises-with-solutions/)
- [GeeksforGeeks Python exercises](https://www.geeksforgeeks.org/python/python-exercises-practice-questions-and-solutions/)
- [LeetCode problemset](https://leetcode.com/problemset/)
- [GeeksforGeeks pyramid patterns](https://www.geeksforgeeks.org/python/programs-printing-pyramid-patterns-python/)

## REA installation on this computer

REA 6.8.0 CLI is available at `D:\Coding\rea-cli\rea.cmd`.
Its Codex registration was repaired and `doctor --client codex --json` reported healthy.
Restart Codex to load the connection into a fresh session. This chat did not verify a live REA MCP connection after restart.
REA binaries are installed on this computer separately and are not bundled in this portable dataset ZIP.


## Aapki supplied PDF bhi included hai

`supplied_pdf/Python_Placement_Questions_Suryakanta.pdf` original 65-page PDF ki byte-for-byte copy hai.
Uske Q1 se Q244 tak sabhi 244 numbered questions extract kiye gaye: 181 coding aur 63 theory.
Original question text, supplied answers, topic labels aur page references JSON, JSONL, CSV aur Markdown mein hain.
Line wrapping/typography text extraction mein badal sakti hai; source PDF authoritative rahegi.
PDF answers preserve kiye gaye hain; unke liye new automated tests ya independent correctness review claim nahi kiya gaya.

Combined total: **404 question records = 160 original exercises + 244 supplied-PDF questions**.
Overlapping concepts ko retain kiya gaya hai; 404 distinct concepts ka claim nahi hai.
50 star-pattern exercises 160 originals ke andar included hain.

- `combined/questions.json`, `.jsonl`, `.csv`: all 404 records, with `record_origin` and `record_type` fields.
- `supplied_pdf/questions.*`: PDF-only question/answer exports.
- `supplied_pdf/full_text.txt` and `pages.json`: full extracted page text for context.
- `supplied_pdf/extraction_report.json`: contiguous Q1–Q244 validation, page count and matching original/copy SHA-256.
- Viewer ka **Your PDF · 244** tab PDF questions search karne ke liye hai.

The PDF refers to a companion `python_placement_answers.py`. That companion was not supplied; it is not included or fabricated.
The user-supplied PDF and its extracted contents are excluded from the CC0 dedication for newly authored pack material.
