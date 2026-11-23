#!/usr/bin/env python3
"""Read-only release inventory for the proposed Euclid-use and mediation studies.

This exports existing reviewed decisions, not new semantic classifications.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/euclid-mediation'
INPUTS = ['dataset/data/items.csv', 'dataset/data/title_pages.csv',
          'dataset/data/annotations.csv', 'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
ACTS = [('demonstration', 'Advertised demonstrations'),
        ('translation', 'Explicit linguistic transfer'),
        ('correction', 'Correction or revision'),
        ('addition', 'Advertised additions'),
        ('selection', 'Selection or limited book coverage'),
        ('commentary_explanation', 'Commentary or explanation'),
        ('restoration_claim', 'Restoration claim'),
        ('philological_method', 'Philological method'),
        ('symbolic_method', 'Symbolic language or algebraic method')]


def read(name):
    with (ROOT / 'dataset/data' / f'{name}.csv').open(newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    items = {r['item_id']: r for r in read('items')}
    pages = {r['item_id']: r for r in read('title_pages')}
    annotations = {(r['item_id'], r['category_id']): r for r in read('annotations')}
    active = {i for (i, c), r in annotations.items()
              if c == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    hold = set(json.loads((ROOT / INPUTS[-1]).read_text())['item_ids'])
    groups = {g: {i for i in active if items[i]['bibliographic_category'] == g}
              for g in ['Elements', 'other mathematical book']}
    assert [len(v) for v in groups.values()] == [278, 497]
    assert len(active) == 775 and not active & hold
    reviews = json.loads((ROOT / INPUTS[-2]).read_text())['items']
    result = []
    for act, label in ACTS:
        row = {'category_id': 'tp_' + act, 'label': label}
        rates = []
        for prefix, ids in zip(['elements', 'other'], groups.values()):
            counts = Counter(annotations.get((i, 'tp_' + act), {}).get('value', 'missing')
                             for i in ids)
            assert set(counts) <= {'yes', 'no', 'uncertain', 'missing'}
            assessed = counts['yes'] + counts['no']
            rate = 100 * counts['yes'] / assessed
            rates.append(rate)
            row.update({prefix + '_' + k: v for k, v in {
                'total': len(ids), 'yes': counts['yes'], 'no': counts['no'],
                'uncertain': counts['uncertain'], 'missing': counts['missing'],
                'assessed': assessed, 'assessed_pct': f'{rate:.4f}',
                'total_positive_pct': f'{100 * counts["yes"] / len(ids):.4f}'
            }.items()})
        row['difference_pp'] = f'{rates[0] - rates[1]:.4f}'
        result.append(row)
    write('existing_mediation_comparison.csv', result)
    candidates = sorted(i for i in groups['other mathematical book']
                        if annotations.get((i, 'tp_euclid_named'), {}).get('value') == 'yes')
    assert len(candidates) == 52
    packet = ['# Other mathematical items explicitly naming Euclid', '',
              '52 active items selected by existing tp_euclid_named=yes decisions. '
              'This is a reading packet, not newly completed functional coding. '
              'Text is the existing distributed transcription; no new image inspection is claimed.', '']
    inventory = []
    for i in candidates:
        page = pages[i]
        rel = reviews[i]['decisions']['euclid_relation']
        text_path = page['transcription_path']
        text = (ROOT / 'dataset' / text_path).read_text() if text_path else '[No distributed text]'
        inventory.append({'item_id': i, 'year': items[i]['year_start'],
                          'languages': items[i]['languages'],
                          'existing_relation': rel['value'],
                          'source_status': page['source_comparison_status'],
                          'transcription_path': text_path,
                          'transcription_sha256': hashlib.sha256(text.encode()).hexdigest() if text_path else '',
                          'new_functional_coding_status': 'not_started'})
        packet += [f'## {i} ({items[i]["year_start"]})', '',
                   f'Existing relation: {rel["value"]}. {rel.get("rationale", "")}', '',
                   f'Source status: {page["source_comparison_status"]}. Text: {text_path}', '',
                   '```text', text.strip(), '```', '']
    write('euclid_named_other_items.csv', inventory)
    (OUT / 'euclid_named_other_reading_packet.md').write_text('\n'.join(packet))
    (OUT / 'input_manifest.json').write_text(json.dumps({
        'status': 'preliminary inventory; no new semantic coding',
        'inputs_sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in INPUTS},
        'active_elements': 278, 'active_other': 497,
        'reviewed_elements': sum((i, 'tp_euclid_named') in annotations for i in groups['Elements']),
        'reviewed_other': sum((i, 'tp_euclid_named') in annotations for i in groups['other mathematical book']),
        'other_explicitly_naming_euclid': len(candidates),
        'rate_definition': 'yes / (yes + no); uncertain and missing reported separately',
        'unit': 'active bibliographic item, with retained reprints counted separately'
    }, indent=2) + '\n')
    print(f'Exported {len(result)} existing mediation measures and {len(candidates)} Euclid-use candidates to {OUT}')


if __name__ == '__main__':
    main()
