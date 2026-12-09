import ast
import collections
import csv
import hashlib
import importlib.util
import json
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT=Path(__file__).resolve().parents[1] / 'python-dsa-pack-20261031'
WORK=Path(__file__).resolve().parent
sys.path.insert(0,str(WORK))
bank=json.loads((ROOT/'originals/questions.json').read_text(encoding='utf-8'))
catalog=json.loads((ROOT/'catalogs/source_catalog.json').read_text(encoding='utf-8'))
clean={}
for row in catalog:
    # Exclude navigation categories in languages outside the requested Python scope.
    if row['source']=='PYnative' and row['kind']=='category' and 'python' not in row['url']:
        continue
    if row['source']=='HackerRank' and '/challenges/' in row['url']:
        row['url']=row['url'].split('?')[0].rstrip('/')
        if not row['external_id']:
            continue  # The complete public API provides cleaner metadata for these same links.
    key=(row['source'],row['url'],row['title'] if row['kind'] in ('section','exercise_heading') else '')
    clean.setdefault(key,row)
catalog=sorted(clean.values(),key=lambda r:(r['source'],r['kind'],r['title'].lower()))
for i,row in enumerate(catalog,1): row['id']=f'REF-{i:05d}'
(ROOT/'catalogs/source_catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2),encoding='utf-8')
with (ROOT/'catalogs/source_catalog.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(catalog[0]));writer.writeheader();writer.writerows(catalog)
(ROOT/'catalogs/source_catalog.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in catalog)+'\n',encoding='utf-8')

question_kinds={'question_link','exercise_heading'}
coverage=[]
for source in sorted(set(r['source'] for r in catalog)):
    rows=[r for r in catalog if r['source']==source]
    questions=sum(r['kind'] in question_kinds for r in rows)
    coverage.append(dict(source=source,question_title_records=questions,
                         category_or_section_records=sum(r['kind'] in ('category','section') for r in rows),
                         supplied_index_records=sum(r['kind']=='source_index' for r in rows),
                         catalog_complete=source=='HackerRank' and questions==115,
                         content='Titles and URLs only; no third-party question bodies',
                         note={'HackerRank':'All 115 public Python-domain challenge records reported by the API were captured.',
                               'PYnative':'791 exercise headings across 29 Python exercise pages; heading capture is not a claim that every task on each page was indexed.',
                               'GeeksforGeeks':'49 question links from the supplied Python index; linked category pages were not exhaustively crawled.',
                               'GeeksforGeeks Patterns':'Two section links from the supplied article. Original star exercises are provided separately.',
                               'LeetCode':'HTTP 403 blocked the problemset and public sitemap. Only the supplied index URL is included; zero LeetCode questions were captured.'}[source]))
summary=dict(as_of='2026-10-31',all_sites_complete=False,total_reference_records=len(catalog),
             question_title_records=sum(r['kind'] in question_kinds for r in catalog),sources=coverage,
             limitations=['No third-party problem statements, editorials, solutions or hidden tests are included.',
                          'This ZIP is not a complete copy of all questions from the five supplied websites.',
                          'Source titles and URLs are a reference index, not a licensed question bank for republication.',
                          'Records without a specific fragment link to their parent page; locate by the recorded heading.',
                          'Source availability, titles, difficulty and access requirements may change after the capture date.'])
(ROOT/'catalogs/coverage.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')

gallery=[]
for q in bank:
    if q['topic'] not in ('13 Pattern printing','14 More star pattern families'): continue
    spec=importlib.util.spec_from_file_location(q['id'],ROOT/q['solution_file']);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    args=[5,9] if q['slug'] in ('solid-rectangle','hollow-rectangle') else [5]
    gallery.append(dict(id=q['id'],title=q['title'],args=args,lines=m.solve(*args),star_pattern=q['slug'] not in ('number-stair','continuous-number-triangle','pascal-lines','binary-triangle','concentric-square')))
stars=[g for g in gallery if g['star_pattern']]
assert len(stars)==50 and len(bank)==160
(ROOT/'originals/pattern_gallery.json').write_text(json.dumps(gallery,indent=2,ensure_ascii=False),encoding='utf-8')
gallery_md=['# Star pattern gallery\n','50 original star-pattern exercises. These cover common families; the set of possible star patterns is unlimited.','Leading spaces are significant. Rows have no trailing spaces. Full prompts, solutions, starter files and tests are in the question bank.','Samples below are generated by the supplied reference solutions. They are previews, not additional independent test cases.']
for g in stars:
    gallery_md.extend(['\n## '+g['id']+' · '+g['title'],'Arguments: `'+json.dumps(g['args'])+'`','```text\n'+'\n'.join(g['lines'])+'\n```'])
(ROOT/'STAR_PATTERNS.md').write_text('\n\n'.join(gallery_md)+'\n',encoding='utf-8')
(ROOT/'STAR_PATTERNS.txt').write_text('\n\n'.join(g['id']+' | '+g['title']+' | arguments '+str(g['args'])+'\n'+'\n'.join(g['lines']) for g in stars)+'\n',encoding='utf-8')

readme=f'''# Python + DSA portable practice pack

Banaya gaya: 31 October 2026. Python 3.10+; koi third-party dependency nahi.

## Shuru kaise karein

1. ZIP ko extract karein.
2. `START_HERE.html` double-click karein. Offline search, topic filters, source links aur pattern previews available hain.
3. Star patterns ke liye `STAR_PATTERNS.md` ya plain-text `STAR_PATTERNS.txt` kholein. HTML viewer mein “Star patterns” button bhi hai.
4. Practice ke liye `starter_files/` mein solve function complete karein.
5. Terminal mein extracted folder se `python run_tests.py --student --id PYDSA-001` chalayein.
6. Reference solutions verify karne ke liye `python run_tests.py` chalayein.

## Is pack mein kya hai

- {len(bank)} original Python/DSA exercises, har ek ke saath prompt, examples, hint, complexity, Python starter, reference solution aur explicit tests.
- {len(stars)} star-pattern exercises: solid/hollow triangles, pyramids, diamonds, squares, rectangles, rhombuses, hourglasses, butterflies, arrows, circles, letter shapes, diagonals, checkerboards and crosses.
- 5 extra number-pattern exercises.
- {sum(len(q['tests']) for q in bank)} tests; reference solution validation is saved in `validation/test_results.json`.
- {summary['question_title_records']} third-party question-title records, plus category and supplied-index links; source catalog totals {len(catalog)} records.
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

REA 6.8.0 CLI is available at `D:\\Coding\\rea-cli\\rea.cmd`.
Its Codex registration was repaired and `doctor --client codex --json` reported healthy.
Restart Codex to load the connection into a fresh session. This chat did not verify a live REA MCP connection after restart.
REA binaries are installed on this computer separately and are not bundled in this portable dataset ZIP.
'''
(ROOT/'README.md').write_text(readme,encoding='utf-8')
(ROOT/'CONTENT_LICENSE.md').write_text('''# Content provenance and reuse

The original exercises, original reference solutions, starter files, pattern galleries, offline viewer,
test runner and packaging scripts authored for this pack are dedicated under CC0 1.0 Universal,
to the extent permitted by law. The dedication excludes all third-party source material and trademarks.
The applicable CC0 legal code is available at https://creativecommons.org/publicdomain/zero/1.0/legalcode.en .

The source catalog contains descriptive titles, identifiers, category headings and URLs to the five supplied sources.
Those records are attributed reference metadata. No license to redistribute the sources' full questions, examples,
editorials, solutions, proprietary tests, or other content is granted by this pack. The original material does not
claim to be authored by, approved by, or equivalent to the complete catalogs of those providers.

No source problem bodies, downloaded article copies, hidden test sets or paid question exports are packaged.
REA is a separately installed MIT-licensed tool; it is not redistributed in this archive.
''',encoding='utf-8')
(ROOT/'IMPORT_GUIDE.md').write_text('''# Importing the original exercises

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
''',encoding='utf-8')
(ROOT/'STUDY_PLAN.md').write_text('''# Suggested 8-week practice route

1. Week 1: Python basics and number algorithms. Explain edge cases before coding.
2. Week 2: Strings, dictionaries, sets and list transformations.
3. Week 3: Matrices, sliding windows, prefix sums, binary search and sorting.
4. Week 4: Python language practice, stacks, queues, linked lists and caches.
5. Week 5: Binary trees, graph traversals and graph representations.
6. Week 6: Weighted graphs, dynamic programming and subsequences.
7. Week 7: Backtracking, combinations, permutations and queen placements.
8. Week 8: Revisit missed questions and practice timed mixed sets.

Practice 2–4 star patterns alongside each day's main topics. Sketch coordinates and spacing first.
For every exercise: read the function contract, write one extra edge case, attempt the starter,
run its tests, and only then inspect the reference solution. Consult source links for additional exercises.
''',encoding='utf-8')

HTML=r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Python + DSA · Practice Library</title>
<style>
:root{color-scheme:light;--ink:#172a2c;--muted:#5d6f6e;--paper:#f6f5ef;--card:#fff;--accent:#166351;--line:#dce3dc}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,sans-serif}header,main,footer{max-width:1160px;margin:auto;padding:28px 24px}header{padding-top:52px}.eyebrow{font-size:12px;letter-spacing:.16em;color:var(--accent);font-weight:750}h1{font-size:clamp(34px,6vw,62px);line-height:1.08;letter-spacing:-.045em;margin:14px 0}h2{font-size:21px;margin:0 0 10px}p{margin:8px 0;color:var(--muted)}.stats{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}.stat{background:#e8eee5;border-radius:12px;padding:14px 22px;min-width:150px}.stat b{display:block;font-size:27px;line-height:1.2}.stat span{font-size:13px;color:var(--muted)}.notice{border-left:4px solid #b68d3f;background:#f1ead8;padding:14px 18px;border-radius:0 8px 8px 0;color:#594823;margin-bottom:24px}.toolbar{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}.toolbar>*{font:inherit;border:1px solid #cad6cc;border-radius:8px;background:white;padding:10px 13px}input{flex:1;min-width:230px}button{cursor:pointer}button:hover{filter:brightness(.96)}button.active,.primary{background:var(--accent);color:#fff;border-color:var(--accent)}button:focus-visible,a:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #c4903f;outline-offset:3px}.counts{font-size:14px;color:var(--muted);margin:20px 0 12px}.card{border:1px solid var(--line);background:var(--card);border-radius:12px;margin:13px 0;padding:22px}.meta{font-size:12px;color:var(--accent);font-weight:650;letter-spacing:.02em}.card h2{margin-top:6px}.tags{display:flex;gap:16px;align-items:center;flex-wrap:wrap}.check{font-size:13px;margin-left:auto;color:var(--muted)}.check input{min-width:0;width:auto;margin-right:6px}.card p{color:var(--ink)}summary{cursor:pointer;color:var(--accent);padding:8px 0;font-weight:600}pre{overflow:auto;background:#f0f4ef;padding:16px;border-radius:8px;font:14px/1.55 Consolas,monospace;tab-size:4;white-space:pre}.complexity{font-size:13px;color:var(--muted)}a{color:var(--accent);text-underline-offset:3px}table{width:100%;border-collapse:collapse;background:white;font-size:14px}td,th{text-align:left;padding:13px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.05em}.table-wrap{overflow:auto;border:1px solid var(--line);border-radius:12px}.pager{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:20px 0}.pager button{font:inherit;padding:8px 18px;border:1px solid #cad6cc;border-radius:8px;background:white}.pager button:disabled{opacity:.4;cursor:default}footer{font-size:13px;color:var(--muted);padding-bottom:48px}.files{display:flex;gap:20px;flex-wrap:wrap}.empty{padding:36px;text-align:center;background:white;border-radius:12px}@media(max-width:600px){header,main,footer{padding-left:16px;padding-right:16px}.stat{min-width:0;flex:1;padding:12px}.stat b{font-size:24px}.card{padding:16px}.toolbar select{width:100%}.check{margin-left:0}}
</style></head><body>
<header><div class="eyebrow">YOUR OFFLINE PRACTICE LIBRARY · 31 OCT 2026</div><h1>Python + DSA</h1><p>Build the fundamentals. Practice the patterns. Keep your progress.</p>
<div class="stats"><div class="stat"><b>160</b><span>original exercises</span></div><div class="stat"><b>50</b><span>star patterns</span></div><div class="stat"><b>489</b><span>verified tests</span></div><div class="stat"><b>__REF_COUNT__</b><span>source question titles</span></div></div></header>
<main><div class="notice">Source coverage is partial. The source catalog contains titles and links; full source questions are not included. LeetCode returned HTTP 403, so no LeetCode questions were captured. <a href="catalogs/coverage.json">See coverage</a>.</div>
<div class="toolbar"><button id="originalTab" class="active">Original exercises</button><button id="starTab">Star patterns</button><button id="sourceTab">Source catalog</button><button id="exportProgress">Export progress</button></div>
<div class="toolbar"><input id="search" type="search" aria-label="Search exercises" placeholder="Search by topic, title, or question ID…"><select id="filter" aria-label="Filter by topic or source"></select><select id="status" aria-label="Filter by completion"><option value="all">All progress</option><option value="todo">To practice</option><option value="done">Completed</option></select></div>
<div id="counts" class="counts" aria-live="polite"></div><div id="results"></div><div class="pager"><button id="prev">Previous</button><span id="pageLabel"></span><button id="next">Next</button></div>
<noscript><p>Enable JavaScript for the searchable viewer, or open <a href="originals/questions.md">the question book</a> and <a href="STAR_PATTERNS.txt">the star gallery</a>.</p></noscript></main>
<footer><div class="files"><a href="README.md">Read me</a><a href="STAR_PATTERNS.txt">Star gallery</a><a href="originals/questions.json">Original JSON</a><a href="originals/questions.jsonl">Original JSONL</a><a href="originals/questions.csv">Original CSV</a><a href="IMPORT_GUIDE.md">Import guide</a><a href="validation/test_results.json">Test report</a></div><p>Original exercises: CC0-1.0. Third-party source metadata keeps its attribution. Run Python tests locally using the included runner.</p></footer>
<script id="packData" type="application/json">__DATA__</script>
<script>
const data=JSON.parse(document.getElementById('packData').textContent);
const $=id=>document.getElementById(id), esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let mode='original',page=0,done={};const PAGE=25;try{done=JSON.parse(localStorage.getItem('python-dsa-20261031-progress')||'{}')}catch(e){}
function save(){try{localStorage.setItem('python-dsa-20261031-progress',JSON.stringify(done))}catch(e){}}
const starIds=new Set(data.gallery.filter(g=>g.star_pattern).map(g=>g.id)),galleryById=new Map(data.gallery.map(g=>[g.id,g]));
function filterOptions(){const values=[...new Set((mode==='source'?data.catalog:data.bank).map(q=>mode==='source'?q.source:q.topic))].sort();$('filter').innerHTML='<option value="">'+(mode==='source'?'All sources':'All topics')+'</option>'+values.map(v=>'<option>'+esc(v)+'</option>').join('');$('status').hidden=mode==='source'}
function setMode(value){mode=value;page=0;$('search').value='';for(const [id,m] of [['originalTab','original'],['starTab','star'],['sourceTab','source']])$(id).classList.toggle('active',m===mode);filterOptions();render()}
function render(){const needle=$('search').value.trim().toLowerCase(),filter=$('filter').value,status=$('status').value;
const list=(mode==='source'?data.catalog:data.bank).filter(q=>mode!=='star'||starIds.has(q.id)).filter(q=>!filter||(mode==='source'?q.source:q.topic)===filter).filter(q=>!needle||[q.id,q.title,q.topic,q.source,q.statement].filter(Boolean).join(' ').toLowerCase().includes(needle)).filter(q=>mode==='source'||status==='all'||(status==='done'?!!done[q.id]:!done[q.id]));
const pages=Math.max(1,Math.ceil(list.length/PAGE));page=Math.min(page,pages-1);const visible=list.slice(page*PAGE,(page+1)*PAGE);
$('counts').textContent=list.length+' '+(mode==='source'?'reference records':'exercises')+' · '+Object.values(done).filter(Boolean).length+' of 160 original exercises marked complete';
if(mode==='source'){$('results').innerHTML='<div class="table-wrap"><table><thead><tr><th>Source</th><th>Title / link</th><th>Record type</th></tr></thead><tbody>'+visible.map(q=>'<tr><td>'+esc(q.source)+'</td><td><a href="'+esc(q.url)+'" target="_blank" rel="noopener noreferrer">'+esc(q.title)+'</a></td><td>'+esc(q.kind.replaceAll('_',' '))+'</td></tr>').join('')+'</tbody></table></div>'}
else{$('results').innerHTML=visible.map(q=>{const g=galleryById.get(q.id);return '<article class="card"><div class="tags"><span class="meta">'+esc(q.id)+' · '+esc(q.topic)+' · '+esc(q.difficulty)+'</span><label class="check"><input type="checkbox" data-id="'+esc(q.id)+'" '+(done[q.id]?'checked':'')+'>Completed</label></div><h2>'+esc(q.title)+'</h2><p>'+esc(q.statement)+'</p><pre>'+esc(q.signature)+'</pre>'+(g?'<details '+(mode==='star'?'open':'')+'><summary>Pattern preview · arguments '+esc(JSON.stringify(g.args))+'</summary><pre>'+esc(g.lines.join('\n'))+'</pre></details>':'')+'<details><summary>Examples &amp; hint</summary><pre>'+esc(JSON.stringify(q.examples,null,2))+'</pre><p>'+esc(q.hint)+'</p></details><details><summary>Reference solution</summary><pre>'+esc(q.solution)+'</pre><div class="complexity">'+esc(q.complexity)+'</div><p><a href="'+esc(q.starter_file)+'">Starter file</a> · <a href="'+esc(q.solution_file)+'">Solution file</a></p></details></article>'}).join('');for(const input of document.querySelectorAll('[data-id]'))input.addEventListener('change',()=>{done[input.dataset.id]=input.checked;save();render()})}
if(!list.length)$('results').innerHTML='<div class="empty">No matches. Try another topic or search.</div>';
$('pageLabel').textContent='Page '+(page+1)+' of '+pages;$('prev').disabled=page===0;$('next').disabled=page>=pages-1;}
$('originalTab').onclick=()=>setMode('original');$('starTab').onclick=()=>setMode('star');$('sourceTab').onclick=()=>setMode('source');
for(const id of ['search','filter','status'])$(id).addEventListener(id==='search'?'input':'change',()=>{page=0;render()});
$('prev').onclick=()=>{page--;render();$('counts').scrollIntoView({block:'start'})};$('next').onclick=()=>{page++;render();$('counts').scrollIntoView({block:'start'})};
$('exportProgress').onclick=()=>{const blob=new Blob([JSON.stringify({pack:'python-dsa-20261031',completed_ids:Object.keys(done).filter(id=>done[id])},null,2)],{type:'application/json'});const link=document.createElement('a');link.href=URL.createObjectURL(blob);link.download='python-dsa-progress.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000)};
filterOptions();render();
</script></body></html>'''
payload=json.dumps(dict(bank=bank,catalog=catalog,gallery=gallery),ensure_ascii=False).replace('<','\\u003c')
HTML=HTML.replace('__REF_COUNT__',str(summary['question_title_records'])).replace('__DATA__',payload)
(ROOT/'START_HERE.html').write_text(HTML,encoding='utf-8')

# Validate pack invariants and all Python files without creating bytecode artifacts.
for q in bank:
    assert len(q['tests'])>=2 and q['statement'] and q['hint'] and q['solution']
    assert (ROOT/q['starter_file']).is_file() and (ROOT/q['solution_file']).is_file()
    assert len(q['examples'])==2
for file in ROOT.rglob('*.py'): ast.parse(file.read_text(encoding='utf-8'))
assert len({q['id'] for q in bank})==len(bank)
assert len({r['id'] for r in catalog})==len(catalog)
assert sum(r['source']=='HackerRank' and r['kind']=='question_link' for r in catalog)==115
assert all(not r['statement_included'] for r in catalog)
report=json.loads((ROOT/'validation/test_results.json').read_text(encoding='utf-8'))
assert report['passed'] and report['questions']==len(bank)
manifest=dict(pack='Python + DSA portable practice pack',created_date='2026-10-31',
              original_exercises=len(bank),star_pattern_exercises=len(stars),number_pattern_exercises=5,
              reference_title_records=summary['question_title_records'],all_reference_records=len(catalog),
              reference_catalog_complete=False,tests=report['tests_run'],reference_tests_passed=report['passed'],
              topic_counts=dict(collections.Counter(q['topic'] for q in bank)),
              source_coverage=coverage,entrypoint='START_HERE.html',original_license='CC0-1.0',
              third_party_statements_included=False,python_requirement='3.10+',external_python_dependencies=[])
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
if (ROOT/'supplied_pdf/questions.json').is_file():
    from include_pdf import integrate
    integrate(ROOT,bank)
# Keep the metadata collector for transparency; raw third-party response bodies were never saved.
(ROOT/'tools').mkdir(exist_ok=True)
for name in ('collect_catalogs.py','build_originals.py'):
    source=(WORK/name).read_text(encoding='utf-8')
    source=source.replace("OUT = Path(__file__).resolve().parents[1] / 'python-dsa-pack-20261031'","OUT = Path(__file__).resolve().parents[1]")
    (ROOT/'tools'/name).write_text(source,encoding='utf-8')

files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='CHECKSUMS.sha256']
checksum='\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(ROOT).as_posix() for p in sorted(files))+'\n'
(ROOT/'CHECKSUMS.sha256').write_text(checksum,encoding='utf-8')
archive=ROOT.parent/'Python_DSA_Practice_Pack_2026-11-01.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(ROOT.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            z.write(p,arcname=ROOT.name+'/'+p.relative_to(ROOT).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    entries=len(z.infolist())
print(json.dumps(dict(zip=str(archive),bytes=archive.stat().st_size,files=entries,
                      original_questions=len(bank),star_patterns=len(stars),reference_titles=summary['question_title_records'],
                      source_records=len(catalog),tests=report['tests_run'],test_failures=report['failed_tests_or_loads']),indent=2))
