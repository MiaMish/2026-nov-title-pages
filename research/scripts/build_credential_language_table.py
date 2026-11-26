#!/usr/bin/env python3
"""Tabulate existing credential decisions; do not infer new classifications."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/credential-language'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']


def read(path):
    with (ROOT / path).open(newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows, fields):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    items = {r['item_id']: r for r in read(INPUTS[0])}
    annotations = read(INPUTS[1])
    active = {r['item_id'] for r in annotations
              if r['category_id'] == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    hold = set(json.loads((ROOT / INPUTS[3]).read_text())['item_ids'])
    assert len(active) == 775 and not active & hold
    assert sum(items[k]['bibliographic_category'] == 'Elements' for k in active) == 278
    credential = {r['item_id']: r for r in annotations
                  if r['category_id'] == 'tp_institutional_credential'}
    review = json.loads((ROOT / INPUTS[2]).read_text())['items']
    inventory, groups = [], defaultdict(Counter)
    for k in sorted(active):
        item = items[k]
        # Exclusive combinations prevent multilingual items being counted twice.
        language = ', '.join(sorted(set(s.strip() for s in item['languages'].split(',')
                                       if s.strip()))) or 'Unknown'
        value = credential.get(k, {}).get('value', 'unassessed')
        assert value in {'yes', 'no', 'uncertain', 'unassessed'}
        decision = review.get(k, {}).get('decisions', {}).get('institutional_credential', {})
        if value != 'unassessed':
            assert decision.get('value') == value, k
        subtype = decision.get('subtype', '') if value == 'yes' else ''
        inventory.append(dict(item_id=k, bibliographic_category=item['bibliographic_category'],
                              language=language, credential=value, existing_subtype=subtype,
                              evidence_wording=decision.get('evidence', {}).get('wording', ''),
                              source_reference=credential.get(k, {}).get('source_reference', '')))
        for scope in ['All active', item['bibliographic_category']]:
            groups[scope, language][value] += 1
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for (scope, language), counts in sorted(groups.items()):
        binary = counts['yes'] + counts['no']
        rows.append(dict(scope=scope, language=language, total=sum(counts.values()),
                         yes=counts['yes'], no=counts['no'], uncertain=counts['uncertain'],
                         unassessed=counts['unassessed'], binary_denominator=binary,
                         yes_pct_binary=f'{100*counts["yes"]/binary:.1f}' if binary else ''))
    write('by_language.csv', rows, ['scope', 'language', 'total', 'yes', 'no', 'uncertain',
                                   'unassessed', 'binary_denominator', 'yes_pct_binary'])
    write('item_inventory.csv', inventory, list(inventory[0]))
    subtype_counts = Counter((r['bibliographic_category'], r['language'],
                              r['existing_subtype'] or 'Not recorded')
                             for r in inventory if r['credential'] == 'yes')
    write('existing_subtypes.csv', [dict(corpus=c, language=l, existing_subtype=s, count=n)
                                  for (c, l, s), n in sorted(subtype_counts.items())],
          ['corpus', 'language', 'existing_subtype', 'count'])
    provenance = dict(inputs_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
                                    for p in INPUTS},
                      active_items=len(active),
                      decisions=dict(Counter(r['credential'] for r in inventory)),
                      positive_existing_subtypes=dict(Counter(r['existing_subtype'] or 'Not recorded'
                                      for r in inventory if r['credential'] == 'yes')))
    (OUT / 'provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')
    (OUT / 'METHODS.txt').write_text('''Adapter institutional credentials by language

Inputs: current dataset/data/items.csv and annotations.csv, with existing
subtypes/evidence from dataset/scripts/inputs/semantic_review.json. Input hashes
are in provenance.json. Rebuild: python3 research/scripts/build_credential_language_table.py

Population: 775 active items (278 Elements, 497 other mathematics), selected by
in_comparison_1482_1705=yes. The 30 temporary holds are excluded. Retained reprints
count separately. Each item represents its selected title leaf; no new reading,
classification, transcription, or release change is made.

Measure: tp_institutional_credential. The approved definition concerns a named
contributor presented through institutional office or affiliation; includes
court/sovereign and civic appointments and academic offices without named
institutions. Occupational descriptions alone do not qualify. This is not a
measure of institutional audience or actual book use. It is not newly restricted
to a particular contributor role beyond the existing annotation definition.

Language is the bibliographic languages field, not a separately verified language
of every credential phrase or selected title leaf. Combinations are normalized
alphabetically and kept as exclusive rows. Percentages use yes/(yes+no), excluding
uncertain and unassessed. Missing coverage is not a negative decision.

The subtype table only copies explicitly stored subtypes for positive decisions.
Not recorded means no subtype supplied, not no institutional credential.
These partial labels are not an exhaustive academic/military/religious taxonomy;
there is no new inference from evidence wording or other category flags.
The item inventory preserves existing wording and annotation source references.
This is a new tabulation of existing annotations; it does not update the retained
historical report or the release package. No manuscript claim is changed.
''')
    print(json.dumps(provenance, indent=2))
    for r in rows:
        if r['scope'] in {'Elements', 'All active'}:
            print(r)


if __name__ == '__main__':
    main()
