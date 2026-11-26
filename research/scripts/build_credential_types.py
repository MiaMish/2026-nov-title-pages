#!/usr/bin/env python3
"""Validate explicit semantic readings and tabulate credential institution types.

No classification is inferred here: research/data/credential-types/review.json
contains the agent's item-specific decisions and is the authored input boundary.
"""
import csv
import hashlib
import json
import io
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'research/data/credential-types'
OUT = ROOT / 'research/results/credential-types'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def csv_read(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def csv_write(name, rows, fields):
    with (OUT / name).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    scheme = json.loads((DATA / 'scheme.json').read_text())
    review = json.loads((DATA / 'review.json').read_text())
    for path, expected in review['input_sha256'].items():
        actual = digest(ROOT / path)
        if path == 'dataset/data/annotations.csv' and actual != expected:
            # The explicitly promoted additive extension changes this file's
            # whole-file hash. Verify the original annotations remain identical,
            # preserving the historical reviewed-input digest rather than
            # replacing it with a post-promotion snapshot.
            with (ROOT / path).open(newline='') as f:
                reader = csv.DictReader(f)
                fields = reader.fieldnames
                original = [r for r in reader if not r['category_id'].startswith('credential_type_')]
            buffer = io.StringIO(newline='')
            writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator='\n')
            writer.writeheader()
            writer.writerows(original)
            actual = hashlib.sha256(buffer.getvalue().encode()).hexdigest()
        assert actual == expected, f'Changed reviewed input: {path}'
    items = {r['item_id']: r for r in csv_read(ROOT / 'dataset/data/items.csv')}
    annotations = csv_read(ROOT / 'dataset/data/annotations.csv')
    active = {r['item_id'] for r in annotations
              if r['category_id'] == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    positives = {r['item_id']: r for r in annotations
                 if r['category_id'] == 'tp_institutional_credential'
                 and r['value'] == 'yes' and r['item_id'] in active}
    holds = set(json.loads((ROOT / 'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json').read_text())['item_ids'])
    semantic = json.loads((ROOT / 'dataset/scripts/inputs/semantic_review.json').read_text())['items']
    assert len(active) == 775 and not active & holds
    assert len(positives) == 312 and set(review['items']) == set(positives)
    assert sum(items[k]['bibliographic_category'] == 'Elements' for k in positives) == 137
    type_ids = [r['id'] for r in scheme['types']]
    labels = {r['id']: r['label'] for r in scheme['types']}
    inventory, decisions, evidence_rows = [], [], []
    for k, reading in sorted(review['items'].items()):
        assert reading['item_id'] == k
        assert reading['original_credential_reference'] == positives[k]['source_reference']
        prior = semantic[k]['decisions']['institutional_credential']
        assert reading['original_credential_evidence'] == prior['evidence']
        assert set(reading['decisions']) == set(type_ids)
        path = ROOT / reading['title_text_path']
        assert digest(path) == reading['title_text_sha256'], k
        text = path.read_text()
        language = ', '.join(sorted(set(s.strip() for s in items[k]['languages'].split(',') if s.strip()))) or 'Unknown'
        row = dict(item_id=k, corpus=items[k]['bibliographic_category'], language=language,
                   typing_status=reading['typing_status'],
                   positive_types='; '.join(reading['positive_types']),
                   uncertain_types='; '.join(reading['uncertain_types']),
                   original_subtype=reading['original_subtype'],
                   original_evidence=prior['evidence'].get('wording', ''),
                   scope_note=reading.get('scope_note', ''),
                   review_reference=f'research/data/credential-types/review.json#/items/{k}')
        yes, uncertain = [], []
        for cat in type_ids:
            d = reading['decisions'][cat]
            value = d['value']
            assert value in scheme['values'] and d['rationale']
            row[cat] = value
            if value == 'yes':
                yes.append(cat)
            elif value == 'uncertain':
                uncertain.append(cat)
            if value != 'no':
                assert d.get('evidence'), (k, cat)
            for ev in d.get('evidence', []):
                assert ev['wording']
                if ev['basis'] == 'retained_own_item_title_text':
                    assert ev['source_reference'] == reading['title_text_path']
                    assert text[ev['start_offset']:ev['end_offset']] == ev['wording'], (k, cat)
                else:
                    assert ev['basis'] == 'prior_own_item_credential_reading'
                    assert ev['source_reference'] == positives[k]['source_reference']
                    assert ev['wording'] == prior['evidence']['wording']
                evidence_rows.append(dict(item_id=k, type_id=cat, value=value,
                                          basis=ev['basis'], wording=ev['wording'],
                                          start_offset=ev.get('start_offset', ''),
                                          end_offset=ev.get('end_offset', ''),
                                          source_reference=ev['source_reference']))
            decisions.append(dict(item_id=k, corpus=row['corpus'], language=language,
                                  type_id=cat, value=value, rationale=d['rationale'],
                                  review_reference=row['review_reference'] + '/decisions/' + cat))
        assert yes == reading['positive_types'] and uncertain == reading['uncertain_types']
        assert yes or uncertain, k
        expected_status = 'typed_with_uncertainty' if yes and uncertain else 'typed' if yes else 'type_unresolved'
        assert reading['typing_status'] == expected_status
        inventory.append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    csv_write('item_labels.csv', inventory, list(inventory[0]))
    csv_write('decisions.csv', decisions, list(decisions[0]))
    csv_write('evidence.csv', evidence_rows, list(evidence_rows[0]))
    summary, language_rows = [], []
    for scope in ['Elements', 'other mathematical book', 'All active positives']:
        subset = [r for r in inventory if scope == 'All active positives' or r['corpus'] == scope]
        for cat in type_ids:
            c = Counter(r[cat] for r in subset)
            summary.append(dict(scope=scope, type_id=cat, label=labels[cat],
                                positive_credential_items=len(subset), yes=c['yes'],
                                no=c['no'], uncertain=c['uncertain'],
                                yes_pct_positive_items=f'{100*c["yes"]/len(subset):.1f}'))
        for language in sorted({r['language'] for r in subset}):
            group = [r for r in subset if r['language'] == language]
            result = dict(scope=scope, language=language, positive_credential_items=len(group),
                          typed_items=sum(bool(r['positive_types']) for r in group),
                          type_unresolved=sum(r['typing_status'] == 'type_unresolved' for r in group))
            for cat in type_ids:
                result[cat] = sum(r[cat] == 'yes' for r in group)
                result[cat + '_uncertain'] = sum(r[cat] == 'uncertain' for r in group)
            language_rows.append(result)
    csv_write('summary.csv', summary, list(summary[0]))
    csv_write('by_language.csv', language_rows, list(language_rows[0]))
    uncertain = [d for d in decisions if d['value'] == 'uncertain']
    csv_write('uncertain_cases.csv', uncertain, list(decisions[0]))
    validation = dict(scope='312 existing positive credential items; 137 Elements / 175 other mathematics',
                      active_items=775, coded_items=len(inventory),
                      decisions=len(decisions), evidence_rows=len(evidence_rows),
                      typing_status=dict(Counter(r['typing_status'] for r in inventory)),
                      uncertain_decisions=len(uncertain),
                      source_hashes_checked=True, exact_new_evidence_spans_checked=True,
                      review_sha256=digest(DATA / 'review.json'),
                      scheme_sha256=digest(DATA / 'scheme.json'),
                      builder_sha256=digest(Path(__file__)),
                      research_builder_changes_release=False, author_item_review='pending')
    (OUT / 'validation.json').write_text(json.dumps(validation, indent=2) + '\n')
    print(json.dumps(validation, indent=2))
    for r in summary:
        if r['scope'] == 'All active positives':
            print(f'{r["label"]}: {r["yes"]} yes; {r["uncertain"]} uncertain')


if __name__ == '__main__':
    main()
