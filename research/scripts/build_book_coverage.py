#!/usr/bin/env python3
"""Validate authored active-Elements readings and export counts; never classify titles."""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'dataset/scripts'))
from book_coverage import validate_readings

SOURCE = ROOT / 'research/data/book-coverage'
OUT = ROOT / 'research/results/book-coverage'


def main():
    scheme = json.loads((SOURCE / 'scheme.json').read_text())
    review = json.loads((SOURCE / 'review.json').read_text())
    tables = {}
    for name in ['items', 'title_pages', 'annotations']:
        with (ROOT / 'dataset/data' / (name + '.csv')).open(newline='') as f:
            tables[name] = list(csv.DictReader(f))
    expected = validate_readings(ROOT / 'dataset', tables, scheme, review)
    for name, digest in review['input_sha256'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    counts = Counter(e['value'] for e in review['items'].values())
    assert len(expected) == sum(counts.values()) == 278
    OUT.mkdir(parents=True, exist_ok=True)
    items = {r['item_id']: r for r in tables['items']}
    rows = []
    for i, e in review['items'].items():
        ev = e['evidence']
        rows.append({'item_id': i, 'year': items[i]['year_start'], 'languages': items[i]['languages'],
                     'value': e['value'], 'wording': ev.get('wording', ''),
                     'start_offset': ev.get('start_offset', ''), 'end_offset': ev.get('end_offset', ''),
                     'rationale': e['rationale'], 'evidence_locator': ev['locator'],
                     'transcription_sha256': e['transcription_sha256'] or '',
                     'source_reference': 'research/data/book-coverage/review.json#/items/' + i})
    with (OUT / 'item_readings.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summary = {'category_id': scheme['categories'][0]['category_id'], 'active_elements_items': len(expected),
               'counts': {v: counts[v] for v in scheme['categories'][0]['allowed_values']}, 'binary_denominator': counts['yes'] + counts['no'],
               'positive_percent_binary': round(100 * counts['yes'] / (counts['yes'] + counts['no']), 2),
               'positive_percent_all_active': round(100 * counts['yes'] / len(expected), 2),
               'uncertain_item_ids': [i for i,e in review['items'].items() if e['value']=='uncertain'],
               'unassessed_item_ids': [i for i,e in review['items'].items() if e['value']=='unassessed'],
               'authored_input_sha256': {n: hashlib.sha256((SOURCE/n).read_bytes()).hexdigest() for n in ['scheme.json','review.json']}}
    (OUT / 'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
