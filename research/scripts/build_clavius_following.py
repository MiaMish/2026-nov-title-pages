#!/usr/bin/env python3
"""Reproduce Clavius source-following inventory from authored, evidence-linked readings."""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'dataset/scripts'))
from clavius_following import validate_readings, validate_reference, validate


def main():
    source = ROOT / 'research/data/clavius-following'
    out = ROOT / 'research/results/clavius-following'
    out.mkdir(parents=True, exist_ok=True)
    scheme, review = [json.loads((source / (n + '.json')).read_text()) for n in ['scheme', 'review']]
    tables = {}
    for name in ['items', 'annotations', 'title_pages', 'item_places', 'places', 'persons', 'item_persons', 'segments', 'annotation_evidence', 'classification_scheme']:
        with (ROOT / 'dataset/data' / (name + '.csv')).open(newline='') as f:
            tables[name] = list(csv.DictReader(f))
    validate_readings(ROOT / 'dataset', tables, scheme, review)
    for name in ['scheme', 'review']:
        if (source / (name + '.json')).read_bytes() != (ROOT / 'dataset/scripts/inputs' / ('clavius_following_' + name + '_2026-11-25.json')).read_bytes():
            raise ValueError('Research and promoted Clavius inputs differ')
    validate(ROOT / 'dataset', tables)
    validate_reference(ROOT / 'dataset', tables)
    items = {r['item_id']: r for r in tables['items']}
    names = {r['place_id']: r['preferred_name'] for r in tables['places']}
    places = defaultdict(set)
    for r in tables['item_places']:
        if r['relationship_type'] == 'printing_place':
            places[r['item_id']].add(names[r['place_id']])
    rows = []
    for i, e in review['items'].items():
        ev = e['reference']['evidence']
        rows.append({'item_id': i, 'year': items[i]['year_start'], 'value': e['reference']['value'], 'source_following_value': e['value'],
                     'cities': '; '.join(sorted(places[i])), 'subtype': e['reference']['subtype'],
                     'wording': ev.get('wording', ''), 'rationale': e['reference']['rationale'],
                     'start_offset': ev.get('start_offset', ''), 'end_offset': ev.get('end_offset', ''),
                     'transcription_sha256': e['transcription_sha256'] or '',
                     'source_reference': 'scripts/inputs/clavius_following_review_2026-11-25.json#/items/' + i + '/reference'})
    for filename, selected in [('item_readings.csv', rows), ('positive_items.csv', [r for r in rows if r['value'] == 'yes'])]:
        with (out / filename).open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(selected)
    counts = Counter(e['reference']['value'] for e in review['items'].values())
    cities = Counter(c for i,e in review['items'].items() if e['reference']['value'] == 'yes' for c in places[i])
    summary = {'category_id': scheme['categories'][0]['category_id'], 'active_elements': 278, 'source_following_category_id': 'tp_clavius_source_following',
               'source_following_counts': dict(Counter(e['value'] for e in review['items'].values())),
               'assessed_title_texts': counts['yes'] + counts['no'] + counts['uncertain'],
               'counts': dict(counts), 'city_counts': dict(sorted(cities.items())),
               'subtype_counts': dict(Counter(e['reference']['subtype'] for e in review['items'].values() if e['reference']['value'] == 'yes')),
               'input_sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in [source/'scheme.json', source/'review.json']}}
    (out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
