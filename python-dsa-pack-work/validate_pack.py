import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

root=Path(__file__).resolve().parents[1] / 'python-dsa-pack-20261031'
html=(root/'START_HERE.html').read_text(encoding='utf-8')
scripts=re.findall(r'<script(?: [^>]*)?>(.*?)</script>',html,re.S)
embedded=json.loads(scripts[0])
assert len(embedded['bank'])==160 and len(embedded['pdf'])==244
assert html.count('id="pdfTab"')==1
questions=json.loads((root/'combined/questions.json').read_text(encoding='utf-8'))
assert len(questions)==404
assert len({q['id'] for q in questions})==404
supplied=json.loads((root/'supplied_pdf/questions.json').read_text(encoding='utf-8'))
assert [q['source_question_number'] for q in supplied]==list(range(1,245))
assert supplied[180]['pages']==[55]
for q in questions:
    assert q['statement'] and q['title'] and q['topic']
for q in supplied:
    assert q['answer_text'] and 5<=q['source_page_start']<=65
    assert (root/q['source_file']).is_file()
checksum_count=0
for line in (root/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
    checksum_count+=1
parser=argparse.ArgumentParser(description='Validate the practice pack and, optionally, a ZIP of it.')
parser.add_argument('--archive',type=Path)
args=parser.parse_args()
archive_bytes=None
if args.archive is not None:
    with zipfile.ZipFile(args.archive) as archive:
        assert archive.testzip() is None
        for entry in archive.infolist():
            relative=Path(entry.filename).relative_to(root.name)
            assert archive.read(entry.filename)==(root/relative).read_bytes(),entry.filename
    archive_bytes=args.archive.stat().st_size
print(json.dumps(dict(combined=404,pdf_ids='Q1-Q244 complete',pdf_question_181_page=supplied[180]['pages'],
                      checksum_files_verified=checksum_count,zip_bytes=archive_bytes,
                      embedded_viewer_counts='passed'),indent=2))
