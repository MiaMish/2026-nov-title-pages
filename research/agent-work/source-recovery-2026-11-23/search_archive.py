#!/usr/bin/env python3
"""Record Internet Archive discovery searches for the outstanding sources."""
import concurrent.futures
import json
import re
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'EuclidTitlePageResearch/1.0 (source recovery)'})
    with urllib.request.urlopen(request, timeout=35) as response:
        return response.read()


def search(target):
    bibliography = target['bibliography']
    creator = bibliography.get('author_or_editor', '').split(',')[0].split()
    surname = creator[-1] if creator else ''
    surname = ''.join(c for c in unicodedata.normalize('NFKD', surname) if not unicodedata.combining(c))
    year = bibliography.get('year', '')
    if surname:
        query = f'mediatype:texts AND year:{year} AND (creator:"{surname}" OR title:"{surname}")'
    else:
        query = f'mediatype:texts AND year:{year} AND (title:Euclid* OR title:Theodos*)'
    url = 'https://archive.org/advancedsearch.php?' + urllib.parse.urlencode({
        'q': query, 'output': 'json', 'rows': 30,
        'fl[]': ['identifier', 'title', 'date', 'creator', 'publisher'],
    }, doseq=True)
    record = {'item_id': target['item_id'], 'query': query, 'url': url}
    try:
        data = json.loads(fetch(url))['response']
        record.update(num_found=data['numFound'], candidates=data['docs'])
    except Exception as error:
        record['error'] = str(error)
    return record


if __name__ == '__main__':
    targets = json.loads((HERE / 'gap-targets.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(search, targets))
    (HERE / 'archive-searches.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    for record in results:
        if record.get('candidates'):
            print(record['item_id'], record['num_found'], [(r['identifier'], r.get('title')) for r in record['candidates']][:8])
    print('Queries:', len(results), 'Errors:', sum('error' in r for r in results))
