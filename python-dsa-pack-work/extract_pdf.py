"""Extract the user-supplied PDF without executing or following its contents."""
import argparse
import csv
import hashlib
import json
import re
import shutil
from pathlib import Path
import pdfplumber

ROOT=Path(__file__).resolve().parents[1] / 'python-dsa-pack-20261031'
OUT=ROOT/'supplied_pdf'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('source',type=Path,nargs='?',default=OUT/'Python_Placement_Questions_Suryakanta.pdf')
SOURCE=parser.parse_args().source.resolve()
OUT.mkdir(exist_ok=True)
if SOURCE!=(OUT/SOURCE.name).resolve():
    shutil.copyfile(SOURCE,OUT/SOURCE.name)
sha=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
rows=[];current=None;topic='';pages=[]
with pdfplumber.open(SOURCE) as pdf:
    for number,page in enumerate(pdf.pages,1):
        raw=page.extract_text(layout=True)
        pages.append(dict(page=number,text=raw))
        lines=page.extract_text_lines(return_chars=True)
        code_left=min((c['x0'] for c in page.chars if 'Courier' in c['fontname']),default=72)
        for line in lines:
            if line['top']<45 or line['top']>page.height-45: continue
            text=line['text'].strip()
            chars=line['chars']
            fonts={c['fontname'] for c in chars if c.get('text','').strip()}
            bold=bool(fonts) and all('Bold' in f for f in fonts)
            maximum=max((c['size'] for c in chars),default=0)
            if number<5 or number==56: continue  # Cover, contents, and part-divider pages.
            if bold and maximum>=13 and re.match(r'^(?:\d+|[A-D])\.\s',text):
                topic=text
                current=None
                continue
            if bold and maximum>=13:
                # Part dividers and continuation of large section headings are not answers.
                if current is None and topic and not text.startswith('PART '): topic+=' '+text
                continue
            match=re.match(r'^Q(\d+)\.\s*(.*)',text)
            if match and bold:
                qnumber=int(match.group(1))
                current=dict(id=f'PDF-Q{qnumber:03d}',source_question_number=qnumber,
                             kind='coding' if qnumber<=181 else 'theory',topic=topic,
                             prompt_lines=[match.group(2)],answer_lines=[],pages=[number],
                             _prompt=True)
                rows.append(current)
                continue
            if current is None: continue
            if number not in current['pages']: current['pages'].append(number)
            if bold and current['_prompt']:
                current['prompt_lines'].append(text)
            else:
                current['_prompt']=False
                if fonts and all('Courier' in f for f in fonts):
                    charwidth=next((c['width'] for c in chars if c.get('text')==' ' and c['width']>0),None)
                    if charwidth is None:
                        charwidth=next((c['width'] for c in chars if c['width']>0),5.4)
                    indent=max(0,round((line['x0']-code_left)/charwidth))
                    current['answer_lines'].append(' '*indent+line['text'])
                else:
                    current['answer_lines'].append(text)

for row in rows:
    row['statement']=' '.join(row.pop('prompt_lines')).strip()
    row['title']=row['statement']
    row['answer_text']='\n'.join(row.pop('answer_lines')).strip('\n')
    row.pop('_prompt')
    row.update(content_origin='User-supplied PDF extraction',source_file='supplied_pdf/'+SOURCE.name,
               source_sha256=sha,source_page_start=row['pages'][0],source_page_end=row['pages'][-1],
               source_url='supplied_pdf/'+SOURCE.name+'#page='+str(row['pages'][0]),
               statement_included=True,answer_verification='Preserved as supplied; not independently validated or executed',
               license='User-supplied material; no new license assigned',tests=[])
numbers=[row['source_question_number'] for row in rows]
assert numbers==list(range(1,245)),numbers
assert all(r['statement'] and r['answer_text'] and r['topic'] for r in rows)
assert hashlib.sha256((OUT/SOURCE.name).read_bytes()).hexdigest()==sha
(OUT/'questions.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'questions.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n',encoding='utf-8')
with (OUT/'questions.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['id','source_question_number','kind','topic','statement','answer_text','source_page_start','source_page_end','source_file'],extrasaction='ignore')
    writer.writeheader();writer.writerows(rows)
(OUT/'pages.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'full_text.txt').write_text('\n\n'.join('=== PAGE '+str(p['page'])+' ===\n'+p['text'] for p in pages),encoding='utf-8')
book=['# Questions from the supplied placement PDF','Original wording and supplied answers are preserved. Text extraction may differ from PDF typography; the unchanged PDF is the authoritative source. Answers are not independently verified.']
for row in rows:
    book.extend(['\n## '+row['id']+' · '+row['topic'],f"PDF page {row['source_page_start']} · {row['kind']}",row['statement'],'\nSupplied answer:\n```text\n'+row['answer_text']+'\n```'])
(OUT/'questions.md').write_text('\n\n'.join(book)+'\n',encoding='utf-8')
report=dict(source=str(SOURCE),source_sha256=sha,copied_pdf_sha256=sha,pages=len(pages),
            extracted_questions=len(rows),coding=sum(r['kind']=='coding' for r in rows),theory=sum(r['kind']=='theory' for r in rows),
            ids_contiguous_1_through_244=True,all_have_prompts_and_answers=True,
            code_executed=False,answers_independently_verified=False,
            visual_spot_checks=['PDF page 5 (coding and code blocks)','PDF page 57 (theory)'],
            note='Text is extracted using font-aware lines; the original PDF and complete page text are included to preserve context and formatting.')
(OUT/'extraction_report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
