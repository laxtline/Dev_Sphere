"""Collect public catalog metadata only; never save third-party problem bodies."""
import concurrent.futures
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
LOG = []
ROWS = []
ROOTS = {
    'HackerRank': 'https://www.hackerrank.com/domains/python',
    'PYnative': 'https://pynative.com/python-exercises-with-solutions/',
    'GeeksforGeeks': 'https://www.geeksforgeeks.org/python/python-exercises-practice-questions-and-solutions/',
    'LeetCode': 'https://leetcode.com/problemset/',
    'GeeksforGeeks Patterns': 'https://www.geeksforgeeks.org/python/programs-printing-pyramid-patterns-python/',
}

def fetch(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'StudyCatalog/1.0 (public metadata index)'})
        with urllib.request.urlopen(req, timeout=35) as r:
            raw = r.read(12_000_000)
            body = raw.decode('utf-8', errors='replace')
        LOG.append({'url': url, 'status': 'ok', 'bytes_read': len(raw)})
        return body
    except Exception as e:
        LOG.append({'url': url, 'status': 'unavailable', 'reason': str(e)})
        return ''

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links, self.headings = [], []
        self.a = None
        self.heading = None
        self.skip = 0
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'):
            self.skip += 1
        if tag == 'a':
            self.a = [a.get('href', ''), []]
        if re.fullmatch(r'h[1-6]', tag):
            self.heading = [tag, a.get('id', ''), []]
    def handle_data(self, data):
        if self.skip:
            return
        if self.a is not None:
            self.a[1].append(data)
        if self.heading is not None:
            self.heading[2].append(data)
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if tag == 'a' and self.a:
            self.links.append((self.a[0], ' '.join(''.join(self.a[1]).split())))
            self.a = None
        if re.fullmatch(r'h[1-6]', tag) and self.heading:
            self.headings.append((self.heading[0], self.heading[1], ' '.join(''.join(self.heading[2]).split())))
            self.heading = None

def add(source, title, url, kind='question_link', topic='', difficulty='', premium=None, external_id='', title_origin='source_metadata'):
    if not title or not url.startswith('https://'):
        return
    ROWS.append(dict(source=source, external_id=str(external_id), title=title, url=url, kind=kind,
                     topic=topic, difficulty=difficulty, premium=premium, title_origin=title_origin,
                     statement_included=False, retrieved_date='2026-10-31'))

def collect():
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        pages = dict(zip(ROOTS, pool.map(fetch, ROOTS.values())))
    # PYnative category pages and heading-level exercise titles, excluding all body text.
    p = Page(pages['PYnative'])
    categories = {}
    for href, title in p.links:
        url = urllib.parse.urljoin(ROOTS['PYnative'], href).split('#')[0]
        if urllib.parse.urlparse(url).hostname == 'pynative.com' and 'exercise' in urllib.parse.urlparse(url).path and url != ROOTS['PYnative']:
            if title and 'exercise' in title.lower():
                categories.setdefault(url, title)
    for url, title in categories.items():
        add('PYnative', title, url, 'category', title)
    def category(item):
        url, title = item
        page = Page(fetch(url))
        for level, ident, heading in page.headings:
            if re.match(r'Exercise\s*\d+\s*[:.\-]', heading, re.I):
                # Do not include task bodies, examples, hints, or answer code.
                add('PYnative', heading, url + ('#' + ident if ident else ''), 'exercise_heading', title)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(category, categories.items()))
    # Exact linked question metadata present on the supplied GFG exercise index.
    page = Page(pages['GeeksforGeeks'])
    for href, title in page.links:
        url = urllib.parse.urljoin(ROOTS['GeeksforGeeks'], href)
        parsed = urllib.parse.urlparse(url)
        if parsed.hostname and parsed.hostname.endswith('geeksforgeeks.org'):
            if '/problems/' in parsed.path:
                add('GeeksforGeeks', title, url)
            elif ('practice' in url or 'problem' in url) and any(w in title.lower() for w in ('exercise','coding','problems','problem')):
                add('GeeksforGeeks', title, url, 'category')
    # Pattern section names are metadata; no article examples or code is copied.
    for level, ident, title in Page(pages['GeeksforGeeks Patterns']).headings:
        if level in ('h2', 'h3') and any(w in title.lower() for w in ('pyramid','pattern')):
            add('GeeksforGeeks Patterns', title, ROOTS['GeeksforGeeks Patterns'] + ('#'+ident if ident else ''), 'section')
    # HackerRank's publicly exposed domain metadata endpoint, single complete page.
    url = 'https://www.hackerrank.com/rest/contests/master/tracks/python/challenges?offset=0&limit=50'
    raw = fetch(url)
    hr_total = None
    if raw:
        try:
            data = json.loads(raw)
            hr_total = data.get('total')
            models = list(data.get('models', []))
            if isinstance(hr_total, int):
                for offset in range(50, hr_total, 50):
                    more = fetch(f'https://www.hackerrank.com/rest/contests/master/tracks/python/challenges?offset={offset}&limit=50')
                    if more:
                        models.extend(json.loads(more).get('models', []))
            for row in models:
                slug = row.get('slug')
                if slug:
                    add('HackerRank', row.get('name', slug), f'https://www.hackerrank.com/challenges/{slug}/problem',
                        difficulty=row.get('difficulty_name',''), external_id=row.get('id',''),
                        topic=(row.get('track') or {}).get('name','') if isinstance(row.get('track'),dict) else '')
        except (ValueError, TypeError) as e:
            LOG.append({'url':url,'status':'parse_error','reason':str(e)})
    for href, title in Page(pages['HackerRank']).links:
        url = urllib.parse.urljoin(ROOTS['HackerRank'],href)
        if '/challenges/' in url:
            add('HackerRank', title, url)
    # LeetCode statement API is not used. Public sitemap is a normal URL catalog.
    lc_total = None
    sitemap = fetch('https://leetcode.com/sitemap.xml')
    if sitemap:
        try:
            root = ET.fromstring(sitemap)
            locations = [e.text for e in root.iter() if e.tag.endswith('loc') and e.text]
            child_maps = [u for u in locations if 'sitemap' in u and 'problem' in u]
            if not child_maps and root.tag.endswith('sitemapindex'):
                LOG.append({'url':'https://leetcode.com/sitemap.xml','status':'index_without_problem_sitemap','count':len(locations)})
            def problem_urls(raw):
                try:
                    x = ET.fromstring(raw)
                    return [e.text for e in x.iter() if e.tag.endswith('loc') and e.text and re.match(r'https://leetcode.com/problems/[^/]+/?$',e.text)]
                except ET.ParseError:
                    return []
            found = problem_urls(sitemap)
            for child in child_maps:
                found.extend(problem_urls(fetch(child)))
            for url in sorted(set(found)):
                slug = urllib.parse.urlparse(url).path.strip('/').split('/')[-1]
                add('LeetCode',slug.replace('-',' '),url,title_origin='inferred_from_url_slug')
            lc_total = len(set(found)) or None
        except ET.ParseError as e:
            LOG.append({'url':'https://leetcode.com/sitemap.xml','status':'parse_error','reason':str(e)})
    # Preserve every supplied entry point even when access is unavailable.
    for source, url in ROOTS.items():
        add(source, source + ' — supplied index', url, 'source_index')
    unique = {}
    for row in ROWS:
        key = (row['source'], row['url'], row['title'] if row['kind'] in ('section','exercise_heading') else '')
        unique.setdefault(key,row)
    rows = list(unique.values())
    rows.sort(key=lambda r:(r['source'],r['kind'],r['title'].lower()))
    for i, row in enumerate(rows,1):
        row['id'] = f'REF-{i:05d}'
    by_source = {s:sum(r['source']==s for r in rows) for s in ROOTS}
    summary = {'as_of':'2026-10-31','records':len(rows),'by_source':by_source,
               'hackerrank_api_reported_total':hr_total,'leetcode_sitemap_problem_urls':lc_total,
               'complete_all_sites':False,'limitations':['Catalog metadata only. No third-party statements, solutions, tests or editorials are packaged.',
               'Public availability is not permission to republish third-party problem content.',
               'Coverage is limited to accessible supplied indexes, PYnative exercise headings, HackerRank public domain metadata, and LeetCode public sitemap URLs. See acquisition log.',
               'PYnative and GFG records without fragment IDs link to their parent page; locate by heading/title.',
               'LeetCode titles derived from URL slugs are labeled inferred and lack verified difficulty/premium status.']}
    (OUT/'catalogs'/'source_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'catalogs'/'coverage.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'catalogs'/'acquisition_log.json').write_text(json.dumps(LOG,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2),flush=True)
    print(json.dumps([x for x in LOG if x['status']!='ok'],indent=2),flush=True)

if __name__ == '__main__':
    collect()
