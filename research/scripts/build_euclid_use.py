#!/usr/bin/env python3
"""Validate authored Euclid-use readings and export research tables; never classify text."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'research/data/euclid-use'
OUT = ROOT / 'research/results/euclid-use'


def read(name):
    with (ROOT / 'dataset/data' / f'{name}.csv').open(newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    scheme = json.loads((SOURCE / 'scheme.json').read_text())
    review = json.loads((SOURCE / 'review.json').read_text())
    categories = {c['category_id']: c for c in scheme['categories']}
    items = {r['item_id']: r for r in read('items')}
    pages = {r['item_id']: r for r in read('title_pages')}
    annotations = {(r['item_id'], r['category_id']): r['value'] for r in read('annotations')}
    expected = {i for i, r in items.items() if r['bibliographic_category'] == 'other mathematical book'
                and annotations[(i, 'in_comparison_1482_1705')] == 'yes'
                and annotations.get((i, 'tp_euclid_named')) == 'yes'}
    assert expected == set(review['items']) == set(review['scope_item_ids'])
    assert len(expected) == 52 and len(categories) == 9
    prior = json.loads((ROOT / 'dataset/scripts/inputs/semantic_review.json').read_text())['items']
    OUT.mkdir(parents=True, exist_ok=True)
    long, wide = [], []
    for i, entry in review['items'].items():
        text = (ROOT / 'dataset' / pages[i]['transcription_path']).read_text()
        assert hashlib.sha256(text.encode()).hexdigest() == entry['transcription_sha256']
        assert entry['prior_witness'] == prior[i]['witness']
        assert set(entry['decisions']) == set(categories)
        assert entry['new_image_inspection'] is False
        row = {'item_id': i, 'year': items[i]['year_start'], 'languages': items[i]['languages']}
        for cid, c in categories.items():
            decision = entry['decisions'][cid]
            value, ev = decision['value'], decision['evidence']
            assert value in c['allowed_values'] and decision['rationale']
            assert ev.get('wording') if value in {'yes', 'uncertain'} else ev.get('locator')
            if 'start_offset' in ev:
                assert text[ev['start_offset']:ev['end_offset']] == ev['wording']
            if ev.get('prior_evidence_reference'):
                source_cid = ev['prior_evidence_reference'].split('/decisions/')[1].split('/')[0]
                old = prior[i]['decisions'][source_cid]['evidence']
                assert ev['wording'] == old['wording'] and entry['prior_witness']['image_sha256']
            long.append({'item_id': i, 'category_id': cid, 'value': value,
                         'subtype': decision.get('subtype', ''), 'wording': ev.get('wording', ''),
                         'start_offset': ev.get('start_offset', ''), 'end_offset': ev.get('end_offset', ''),
                         'rationale': decision['rationale'], 'evidence_locator': ev['locator'],
                         'evidence_basis': ev.get('basis', 'complete_text_and_prior_review'),
                         'prior_evidence_reference': ev.get('prior_evidence_reference', ''),
                         'transcription_sha256': entry['transcription_sha256'],
                         'source_reference': 'research/data/euclid-use/review.json#/items/' + i + '/decisions/' + cid})
            row[cid] = value
        row['reading_note'] = entry['reading_note']
        wide.append(row)
    summary = []
    for cid, c in categories.items():
        counts = Counter(r['value'] for r in long if r['category_id'] == cid)
        assessed = counts['yes'] + counts['no']
        summary.append({'category_id': cid, 'label': c['label'], 'eligible': len(expected),
                        'yes': counts['yes'], 'no': counts['no'], 'uncertain': counts['uncertain'],
                        'unassessed': counts['unassessed'], 'assessed': assessed,
                        'assessed_pct': f'{100 * counts["yes"] / assessed:.2f}'})
    write('decisions.csv', long)
    write('items.csv', wide)
    write('summary.csv', summary)
    unresolved = [r for r in wide if not any(r[c] == 'yes' for c in categories)]
    report = ['# How other mathematical works use Euclid', '',
              'Completed agent semantic reading, 23 November 2026. These are newly authored decisions, '
              'not a recount of the existing 23 categories. Independent human double coding was not performed.', '',
              'Population: 52 active other-mathematical items with existing `tp_euclid_named=yes`, '
              'including four names/citations documented in image-only prior evidence. '
              'The wider active other-mathematical corpus is 497 items: 490 reviewed and seven lacking complete verified title-page reviews. '
              'All retained reprints count separately. Elements and the 30 held records are outside this study.', '',
              '| Function | Yes | No | Uncertain | Yes / (yes + no) |',
              '|---|---:|---:|---:|---:|']
    report += [f'| {r["label"]} | {r["yes"]} | {r["no"]} | {r["uncertain"]} | {r["yes"]}/{r["assessed"]} = {r["assessed_pct"]}% |' for r in summary]
    report += ['', 'Functions overlap; totals must not be added. Every eligible item has nine decisions. '
               'No means no qualifying advertised function under the operational rule, not absence from the whole book.', '',
               'Items without a positive function: ' + ', '.join(r['item_id'] for r in unresolved) + '. '
               'Do not force bare identification or a negative comparison into a positive category.', '',
               '## Interpretive boundaries', '',
               '- Authority requires more than naming: a standard/warrant or a documented named exemplar portrait. Iconographic positives are separately labelled.',
               '- Foundation concerns a source basis or prerequisite for another project. A primary Euclidean text or a treatise merely titled De ratione Euclidea is not automatically a positive.',
               '- Methodological model concerns adoption of a Euclidean procedure, not a newly invented method applied to Euclid.',
               '- Extraction includes explicit derivation/reuse of material; subtype proposition_citation identifies a diagram citation rather than claimed verbatim reproduction.',
               '- Practical foundation includes expressly instrumental solution targets and expressly practical Euclidean geometry; these are distinct subtypes, not necessarily foundations in a strict logical sense.',
               '- Accompanying work includes both attributed Euclidean works and separately identified derived treatments. Keep these subtypes separate when interpreting the total.',
               '- Interpretation of interpretatae in bib-24 remains uncertain between linguistic translation and exposition. ustc-60 remains uncertain for correction/contestation because its target is a purported translation.',
               '- Hardy-1 names Euclid I.47 to deny reliance on it. That is not coded as a positive foundation; its special negative relation is preserved in the item note/subtype.',
               '- Bibliographic categories remain frozen even when a title presents a Euclidean text as its primary work. This analysis does not silently reclassify those items.', '',
               '## Evidence and reproduction', '',
               'The reading uses complete distributed transcriptions and explicit prior own-leaf review records. '
               'No new image inspection, source witness or transcription is claimed. Literal text evidence has exact Unicode offsets; '
               'four image-only cases retain the previous evidence reference and witness digest. '
               'Negative decisions carry a scope locator and item-specific reading note.', '',
               'Read [items.csv](items.csv) for one row per item and [decisions.csv](decisions.csv) for all 468 decisions, '
               'wording and rationales. [summary.csv](summary.csv) contains the counts. '
               'The authoritative authored inputs are [scheme.json](../../data/euclid-use/scheme.json) and '
               '[review.json](../../data/euclid-use/review.json). '
               'Rebuild with `python3 research/scripts/build_euclid_use.py` from the repository root. '
               'The exporter validates the exact population, nine decisions per item, current transcription hashes, '
               'prior witness metadata, values and literal offsets. It does not generate semantic decisions.', '',
               '## Manuscript implications', '',
               'This adds a scoped overlapping functional analysis; it does not change the 775 active corpus items '
               '(278 Elements / 497 other mathematics), the 805 stored records, the 23-category core scheme or existing mediation rates. '
               'Use these rates only for the 52 explicit-Euclid other-mathematical title pages. '
               'They are descriptive item frequencies, not independent inventions or general readership/contents claims. '
               'The separate manuscript has not been edited; any use of the new categories/results requires the author’s substantive review.']
    (OUT / 'README.md').write_text('\n'.join(report) + '\n')
    print(f'Validated and exported {len(wide)} items / {len(long)} decisions.')
    for r in summary:
        print(r['label'], r['yes'], 'yes;', r['uncertain'], 'uncertain')


if __name__ == '__main__':
    main()
