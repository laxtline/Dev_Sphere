import csv
import json
import re

def integrate(root, original_bank):
    pdf=json.loads((root/'supplied_pdf/questions.json').read_text(encoding='utf-8'))
    originals=[dict(q,record_origin='original',record_type='coding',answer_verification='489 explicit tests pass across the 160 original exercises') for q in original_bank]
    supplied=[dict(q,record_origin='supplied_pdf',record_type=q['kind']) for q in pdf]
    combined=originals+supplied
    out=root/'combined';out.mkdir(exist_ok=True)
    (out/'questions.json').write_text(json.dumps(combined,ensure_ascii=False,indent=2),encoding='utf-8')
    (out/'questions.jsonl').write_text('\n'.join(json.dumps(q,ensure_ascii=False) for q in combined)+'\n',encoding='utf-8')
    fields=['id','record_origin','record_type','title','topic','statement','answer_text','solution','source_page_start','source_file','license']
    with (out/'questions.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(combined)
    html=(root/'START_HERE.html').read_text(encoding='utf-8')
    match=re.search(r'(<script id="packData" type="application/json">)(.*?)(</script>)',html,re.S)
    data=json.loads(match.group(2));data['pdf']=pdf
    payload=json.dumps(data,ensure_ascii=False).replace('<','\\u003c')
    html=html[:match.start(2)]+payload+html[match.end(2):]
    html=html.replace('<button id="sourceTab">Source catalog</button>','<button id="pdfTab">Your PDF · 244</button><button id="sourceTab">Source catalog</button>')
    html=html.replace('<div class="stat"><b>50</b>', '<div class="stat"><b>244</b><span>questions from your PDF</span></div><div class="stat"><b>50</b>')
    html=html.replace('YOUR OFFLINE PRACTICE LIBRARY · 31 OCT 2026','YOUR OFFLINE PRACTICE LIBRARY · UPDATED 01 NOV 2026')
    html=html.replace('(mode===\'source\'?data.catalog:data.bank)',"(mode==='source'?data.catalog:mode==='pdf'?data.pdf:data.bank)")
    html=html.replace("$('status').hidden=mode==='source'","$('status').hidden=mode==='source'||mode==='pdf'")
    html=html.replace("['sourceTab','source']","['sourceTab','source'],['pdfTab','pdf']")
    html=html.replace("mode==='source'||status==='all'","mode==='source'||mode==='pdf'||status==='all'")
    marker="else{$('results').innerHTML=visible.map(q=>{"
    pdf_render="""else if(mode==='pdf'){$('results').innerHTML=visible.map(q=>'<article class="card"><span class="meta">'+esc(q.id)+' · '+esc(q.kind)+' · PDF page '+q.source_page_start+'</span><h2>'+esc(q.title)+'</h2><p>'+esc(q.topic)+'</p><details><summary>Supplied answer</summary><pre>'+esc(q.answer_text)+'</pre><p class="complexity">Preserved from your PDF; this answer has not been independently tested.</p></details><p><a href="'+esc(q.source_url)+'" target="_blank" rel="noopener noreferrer">Open original PDF at page '+q.source_page_start+'</a></p></article>').join('')}
else{$('results').innerHTML=visible.map(q=>{"""
    assert marker in html
    html=html.replace(marker,pdf_render)
    html=html.replace("$('originalTab').onclick=", "$('pdfTab').onclick=()=>setMode('pdf');$('originalTab').onclick=")
    html=html.replace('<a href="README.md">Read me</a>','<a href="README.md">Read me</a><a href="combined/questions.json">All 404 questions · JSON</a><a href="supplied_pdf/questions.md">PDF question book</a>')
    (root/'START_HERE.html').write_text(html,encoding='utf-8')
    readme=(root/'README.md').read_text(encoding='utf-8')
    readme=readme.replace('Banaya gaya: 31 October 2026.','Updated: 1 November 2026. Website catalog captured: 31 October 2026.')
    readme+='''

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
'''
    (root/'README.md').write_text(readme,encoding='utf-8')
    guide=(root/'IMPORT_GUIDE.md').read_text(encoding='utf-8')
    guide+='''

## All 404 questions including the supplied PDF

Import `combined/questions.json` or `.jsonl` for one unified list. Filter `record_origin`:
`original` gives the 160 new exercises; `supplied_pdf` gives the 244 extracted PDF records.
For original questions, executable reference code is in `solution` and tests are in `tests`.
For PDF questions, supplied prose/code is in `answer_text`; `tests` is empty and `answer_verification`
states that answers have not been independently validated. Do not execute extracted answer text as a Python module.
Use `source_question_number`, `source_page_start`, `source_page_end`, `source_file` and `source_sha256` for provenance.
The combined CSV includes answer_text and solution columns; nested tests remain in JSON/JSONL.
The PDF's source rights are unchanged; no new CC0 license is assigned to supplied content.
'''
    (root/'IMPORT_GUIDE.md').write_text(guide,encoding='utf-8')
    license_path=root/'CONTENT_LICENSE.md'
    license_text=license_path.read_text(encoding='utf-8').replace('No source problem bodies, downloaded article copies, hidden test sets or paid question exports are packaged.', 'No question bodies, downloaded article copies, hidden test sets or paid question exports from the five linked websites are packaged.')
    license_path.write_text(license_text+'''

The user additionally supplied Python_Placement_Questions_Suryakanta.pdf. Its unchanged copy and
the extracted questions/answers in supplied_pdf/ are included at the user's request. These contents
are not newly authored original pack material and are excluded from the CC0 dedication.
Combined exports retain each record's origin and license fields. The PDF's existing rights remain unchanged.
''',encoding='utf-8')
    manifest_path=root/'manifest.json'
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    manifest.update(updated_date='2026-11-01',supplied_pdf_questions=len(pdf),supplied_pdf_coding=181,
                    supplied_pdf_theory=63,combined_question_records=len(combined),supplied_pdf_pages=65,
                    supplied_pdf_answers_independently_tested=False,
                    supplied_pdf_source='supplied_pdf/Python_Placement_Questions_Suryakanta.pdf')
    manifest.pop('third_party_statements_included',None)
    manifest.update(website_problem_statements_included=False,supplied_pdf_statements_included=True)
    manifest_path.write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
    assert len(combined)==404 and len({q['id'] for q in combined})==404
    assert all(q['source_page_start']>=5 and q['answer_text'] for q in pdf)
    return len(combined)
