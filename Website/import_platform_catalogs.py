"""Merge public platform metadata into the Library while retaining existing question IDs."""

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

from deduplicate_library import identity


ROOT = Path(__file__).resolve().parent
LEETCODE_SNAPSHOT = (
    'https://raw.githubusercontent.com/Zanger67/leetcode-question-data/main/data/leetcode_s.json'
)
HACKERRANK_SNAPSHOT = ROOT.parent / 'python-dsa-pack-20261031/catalogs/source_catalog.json'
DIFFICULTIES = {'Easy', 'Medium', 'Hard'}


def read_platforms(leetcode_file, hackerrank_file):
    if leetcode_file:
        data = json.loads(leetcode_file.read_bytes())
    else:
        with urlopen(LEETCODE_SNAPSHOT, timeout=30) as response:
            data = json.load(response)
    listing = data['data']['problemsetQuestionList']
    leetcode = []
    for row in listing['questions']:
        slug = row['titleSlug']
        if not re.fullmatch(r'[a-z0-9-]+', slug):
            raise ValueError(f'Invalid LeetCode slug: {slug}')
        leetcode.append(dict(
            platform='leetcode', id=str(row['frontendQuestionId']), slug=slug,
            title=row['title'], url=f'https://leetcode.com/problems/{slug}/',
            difficulty=row['difficulty'], premium=bool(row['paidOnly']),
            topics=[tag['name'] for tag in row['topicTags']],
        ))
    if len({row['slug'] for row in leetcode}) != listing['total'] or len(leetcode) != listing['total']:
        raise ValueError('LeetCode snapshot is incomplete or has duplicate slugs')

    rows = json.loads(hackerrank_file.read_bytes())
    hackerrank = []
    for row in rows:
        if row['source'] != 'HackerRank' or row['kind'] != 'question_link':
            continue
        match = re.fullmatch(r'https://www\.hackerrank\.com/challenges/([a-z0-9-]+)/problem/?', row['url'])
        if not match:
            raise ValueError(f"Invalid HackerRank challenge URL: {row['url']}")
        slug = match[1]
        hackerrank.append(dict(
            platform='hackerrank-python', id=row['external_id'], slug=slug,
            title=row['title'], url=f'https://www.hackerrank.com/challenges/{slug}/problem',
            difficulty=row['difficulty'], topics=list(filter(None, ['Python', row['topic']])),
        ))
    if not hackerrank or len({row['slug'] for row in hackerrank}) != len(hackerrank):
        raise ValueError('HackerRank snapshot is empty or has duplicate slugs')
    return leetcode, hackerrank


def url_key(url):
    parsed = urlsplit(url)
    return (parsed.netloc.lower(), parsed.path.rstrip('/')) if parsed.netloc else None


def merge(catalog, leetcode, hackerrank):
    questions = catalog['problems']
    ids, titles, urls = {}, {}, {}
    lc_numbers = defaultdict(list)
    for question in questions:
        pid = question['id']
        for alias in [pid, *question.get('aliasIds', [])]:
            ids[alias] = question
        for title in [question['title'], *question.get('aliasTitles', [])]:
            titles.setdefault(identity(title), question)
        for url in [question.get('url', ''), question.get('externalUrl', ''),
                    *(source['url'] for source in question.get('platformSources', []))]:
            if key := url_key(url):
                urls[key] = question
        if pid.startswith('lc-') and question.get('number'):
            lc_numbers[str(question['number'])].append(question)

    counters = {key: Counter() for key in ('leetcode', 'hackerrank-python')}
    for row in leetcode + hackerrank:
        platform = row['platform']
        leet = platform == 'leetcode'
        count = counters[platform]
        pid = ('lc-' if leet else 'hr-python-') + row['slug']
        resolved_by = 'slugOrUrl'
        question = ids.get(pid) or urls.get(url_key(row['url']))
        if question is None and leet and len(lc_numbers[row['id']]) == 1:
            resolved_by = 'number'
            question = lc_numbers[row['id']][0]
        if question is None:
            resolved_by = 'title'
            question = titles.get(identity(row['title']))
        if question is None:
            resolved_by = 'added'
            question = dict(id=pid, slug=row['slug'], title=row['title'],
                            number=row['id'] if leet else '', difficulty='Unknown',
                            companies={}, topics=[], description=False, solutions=0,
                            recordType='source-link', sourceGroup='source-links')
            questions.append(question)
        elif question['id'] != pid and pid not in ids:
            question.setdefault('aliasIds', []).append(pid)
        if question['title'] != row['title'] and row['title'] not in question.get('aliasTitles', []):
            question.setdefault('aliasTitles', []).append(row['title'])
        if row['difficulty'] in DIFFICULTIES and (leet or question['difficulty'] not in DIFFICULTIES):
            question['difficulty'] = row['difficulty']
            question['difficultyBasis'] = 'Source supplied'
        question['topics'] = list(dict.fromkeys(question['topics'] + row['topics']))
        links = question.setdefault('platformSources', [])
        record = {key: row[key] for key in ('platform', 'id', 'title', 'url')}
        if leet:
            record['premium'] = row['premium']
        old_index = next((i for i, link in enumerate(links) if url_key(link['url']) == url_key(row['url'])), None)
        if old_index is None:
            links.append(record)
        else:
            links[old_index] = record
        ids[pid] = question
        titles.setdefault(identity(row['title']), question)
        urls[url_key(row['url'])] = question
        count[resolved_by] += 1

    report = {
        'leetcode': dict(counters['leetcode'], total=len(leetcode), snapshot=LEETCODE_SNAPSHOT),
        'hackerrank-python': dict(counters['hackerrank-python'], total=len(hackerrank),
                                  snapshot='Bundled public HackerRank Python catalog, 2026-10-31'),
        'canonicalQuestions': len(questions),
    }
    catalog['report']['platformCatalogs'] = report
    catalog['report']['problems'] = len(questions)
    if 'deduplication' in catalog['report']:
        catalog['report']['deduplication']['canonicalQuestions'] = len(questions)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--leetcode-file', type=Path)
    parser.add_argument('--hackerrank-file', type=Path, default=HACKERRANK_SNAPSHOT)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    path = args.root / 'data/catalog.json'
    catalog = json.loads(path.read_bytes())
    report = merge(catalog, *read_platforms(args.leetcode_file, args.hackerrank_file))
    temporary = path.with_suffix('.import.json.tmp')
    temporary.write_text(json.dumps(catalog, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    temporary.replace(path)
    print(json.dumps(report, indent=2))
