#!/usr/bin/env python3
"""Validate authored complete-transcription readings and tabulate; never classify."""
import csv
import hashlib
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'research/data/explanatory-role'
OUT = ROOT / 'research/results/explanatory-role'
spec = importlib.util.spec_from_file_location('explanatory_role', BASE / 'release_module.py')
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)


def write(name, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def main():
    scheme = json.loads((BASE / 'scheme.json').read_text())
    review = json.loads((BASE / 'review.json').read_text())
    tables = {name: list(csv.DictReader((ROOT / 'dataset/data' / (name + '.csv')).open(newline='')))
              for name in ['items', 'title_pages', 'annotations']}
    module.validate_readings(ROOT / 'dataset', tables, scheme, review)
    items = {r['item_id']: r for r in tables['items']}
    rows = []
    for i, e in review['items'].items():
        rows.append(dict(item_id=i, year=items[i]['year_start'], languages=items[i]['languages'], value=e['value'],
            credited_explanatory_contributor=e['credited_explanatory_contributor'], expression_type=e['expression_type'],
            explanation_target=e['explanation_target'], rationale=e['rationale'],
            evidence_wording=' || '.join(v['wording'] for v in e['evidence']),
            transcription_path=e['transcription_path'], transcription_sha256=e['transcription_sha256'] or '',
            source_reference='research/data/explanatory-role/review.json#/items/' + i))
    OUT.mkdir(parents=True, exist_ok=True)
    write('item_readings.csv', rows)
    counts = Counter(r['value'] for r in rows)
    binary = counts['yes'] + counts['no']
    summary = dict(category_id=module.CID, active_elements_items=len(rows), assessed_transcriptions=counts['yes']+counts['no']+counts['uncertain'],
        counts={v: counts[v] for v in scheme['allowed_values']}, binary_denominator=binary,
        positive_percent_binary=round(100 * counts['yes'] / binary, 2), positive_percent_all_assessed=round(100 * counts['yes'] / 272, 2),
        positive_percent_all_active=round(100 * counts['yes'] / len(rows), 2),
        positive_expression_types=dict(Counter(r['expression_type'] for r in rows if r['value']=='yes')),
        positive_explanation_targets=dict(Counter(r['explanation_target'] for r in rows if r['value']=='yes')),
        uncertain_item_ids=[r['item_id'] for r in rows if r['value']=='uncertain'],
        unassessed_item_ids=[r['item_id'] for r in rows if r['value']=='unassessed'],
        limits='Item rates, not verb/token counts or unique adapter counts. Broader than explicit explain verbs. Fixed metadata scope; targets expose other works. Source-adapter credit is not attribution to a later translator. Language tables use retained bibliographic metadata, including separately documented discrepancies. Agent interpretations await author review.')
    (OUT / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n')
    for name, key in [('by_language.csv','languages'),('by_period.csv','period')]:
        groups = defaultdict(Counter)
        for r in rows:
            year=int(r['year'])
            group=r[key] if key=='languages' else ('1482–1549' if year<1550 else '1550–1599' if year<1600 else '1600–1649' if year<1650 else '1650–1705')
            groups[group][r['value']]+=1
        result=[]
        for group,c in sorted(groups.items()):
            n=c['yes']+c['no']
            result.append({key:group,'total':sum(c.values()),**{v:c[v] for v in scheme['allowed_values']},'binary_denominator':n,'positive_percent_binary':round(100*c['yes']/n,2) if n else ''})
        write(name,result)
    (OUT / 'provenance.json').write_text(json.dumps(dict(input_sha256=review['input_sha256'],
        authored_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [BASE/'scheme.json',BASE/'review.json',BASE/'release_module.py',Path(__file__)]},
        scope='278 active Elements, retained reprints counted separately, holds excluded; 272 accepted full transcriptions read; no images or extracted-verbs restriction.'),indent=2)+'\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
