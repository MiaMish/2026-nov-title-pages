#!/usr/bin/env python3
"""Tabulate existing editorial categories for Jesuit-marked Elements only."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/jesuit-editorial-practices'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/data/classification_scheme.csv',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json',
          'dataset/scripts/inputs/semantic_review.json']
CATEGORIES = [
    ('selection', 'Selection or extraction'),
    ('addition', 'Additions or supplementation'),
    ('translation', 'Translation'),
    ('commentary_explanation', 'Commentary or explanation'),
    ('demonstration', 'Demonstrations or proofs'),
    ('correction', 'Correction or revision'),
    ('brevity', 'Brevity'),
    ('restoration_claim', 'Restoration'),
    ('philological_method', 'Philological method'),
    ('symbolic_method', 'Symbolic or algebraic method'),
]


def read(path):
    with (ROOT / path).open(newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in INPUTS}
    items = {r['item_id']: r for r in read(INPUTS[0])}
    rows = read(INPUTS[1])
    ann = {(r['item_id'], r['category_id']): r for r in rows}
    assert len(ann) == len(rows)
    active = {k for (k, c), r in ann.items() if c == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    held = set(json.loads((ROOT / INPUTS[3]).read_text())['item_ids'])
    assert len(active) == 775 and not active & held
    elements = {k for k in active if items[k]['bibliographic_category'] == 'Elements'}
    value = lambda k, c: ann.get((k, 'tp_' + c), {}).get('value', 'unassessed')
    marked = {k for k in elements if value(k, 'jesuit_affiliation') == 'yes'}
    unmarked = {k for k in elements if value(k, 'jesuit_affiliation') == 'no'}
    assert (len(elements), len(marked), len(unmarked)) == (278, 56, 216)
    review = json.loads((ROOT / INPUTS[4]).read_text())['items']
    inventory = []
    for k in sorted(elements):
        item = items[k]
        record = dict(item_id=k, year=item['year_start'], languages=item['languages'],
                      jesuit_affiliation=value(k, 'jesuit_affiliation'))
        record.update({'tp_'+c: value(k, c) for c, label in CATEGORIES})
        inventory.append(record)
    write('item_inventory.csv', inventory)
    evidence = []
    for k in sorted(marked):
        for cat, label in CATEGORIES:
            d = review[k]['decisions'][cat]
            assert d['value'] == value(k, cat)
            evidence.append(dict(item_id=k, category_id='tp_'+cat, value=d['value'],
                evidence_wording=d.get('evidence', {}).get('wording', ''),
                existing_rationale=d.get('rationale', ''),
                source_reference=ann[k, 'tp_'+cat]['source_reference']))
    write('marked_existing_evidence.csv', evidence)
    table, comparison, strata = [], [], []
    for cat, label in CATEGORIES:
        counts = {g: Counter(value(k, cat) for k in ids) for g, ids in
                  [('marked', marked), ('unmarked', unmarked), ('all', elements)]}
        assert all(counts[g]['unassessed'] == 0 for g in ['marked', 'unmarked'])
        assert counts['all']['unassessed'] == 6
        m, u, a = counts['marked'], counts['unmarked'], counts['all']
        table.append(dict(category_id='tp_'+cat, category=label, yes=m['yes'],
                          uncertain=m['uncertain'], no=m['no'], assessed=56,
                          percent=f'{100*m["yes"]/56:.1f}'))
        comparison.append(dict(category_id='tp_'+cat, category=label,
            marked_yes=m['yes'], marked_uncertain=m['uncertain'], marked_n=56,
            marked_percent=f'{100*m["yes"]/56:.4f}',
            unmarked_yes=u['yes'], unmarked_uncertain=u['uncertain'], unmarked_n=216,
            unmarked_percent=f'{100*u["yes"]/216:.4f}',
            difference_pp=f'{100*m["yes"]/56-100*u["yes"]/216:.4f}',
            all_yes=a['yes'], all_uncertain=a['uncertain'], all_assessed=272,
            all_percent=f'{100*a["yes"]/272:.4f}'))
        for dimension in ['language_group', 'period']:
            def group(k):
                if dimension == 'language_group':
                    return 'Latin only' if items[k]['languages'] == 'Latin' else 'Other language combinations'
                year = int(items[k]['year_start'])
                return 'Before 1600' if year < 1600 else '1600–1649' if year < 1650 else '1650–1705'
            for key in sorted({group(k) for k in marked | unmarked}):
                row = dict(category_id='tp_'+cat, category=label, dimension=dimension, stratum=key)
                for g, ids in [('marked', marked), ('unmarked', unmarked)]:
                    subset = {k for k in ids if group(k) == key}
                    c = Counter(value(k, cat) for k in subset)
                    row.update({g+'_n': len(subset), g+'_yes': c['yes'], g+'_uncertain': c['uncertain'],
                        g+'_percent': f'{100*c["yes"]/len(subset):.4f}' if subset else ''})
                strata.append(row)
    # Match the supplied table before deriving the requested subset.
    assert [r['all_yes'] for r in comparison] == [124,118,106,97,82,81,55,22,12,11]
    assert [r['all_uncertain'] for r in comparison] == [2,1,4,2,1,1,0,0,2,0]
    write('table.csv', table)
    write('comparison.csv', comparison)
    write('stratified_comparison.csv', strata)
    tex = [r'\begin{table}[htbp]', r'\centering',
        r'\caption{Editorial practices and modes of presentation advertised on Jesuit-marked title pages of the \emph{Elements}.}',
        r'\label{tab:editorial-interventions-jesuit-marked}', r'\small',
        r'\begin{tabular}{lrrr}', r'\toprule',
        r'Category & Yes & Uncertain & \% \\', r'\midrule']
    for j, r in enumerate(table):
        if j:
            tex.append(r'\addlinespace[0.6em]')
        tex.append(f"{r['category']} & {r['yes']} & {r['uncertain']} & {r['percent']} " + r'\\')
    tex += [r'\bottomrule', r'\end{tabular}', r'\smallskip',
        r'\parbox{\linewidth}{\footnotesize Percentages indicate positive classifications relative to the 56 assessed title pages with explicit Jesuit affiliation (\texttt{tp\_jesuit\_affiliation = yes}). Uncertain classifications remain in the denominator but not the numerator. Categories are not mutually exclusive. Retained reprints count separately. Jesuit marking does not by itself establish Jesuit authorship or educational use.}',
        r'\end{table}', '']
    (OUT / 'table.tex').write_text('\n'.join(tex))
    assert all(hashlib.sha256((ROOT / p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (OUT / 'provenance.json').write_text(json.dumps(dict(
        date='2026-11-27', inputs_sha256=hashes, active_items=775, active_elements=278,
        marked=56, unmarked=216, jesuit_unassessed=6,
        denominator='yes + no + uncertain; fixed 56 for the requested table',
        original_supplied_table_reproduced=True, release_inputs_unchanged=True), indent=2)+'\n')
    for r in comparison:
        print(r['category'], f"{r['marked_yes']}/56 ({float(r['marked_percent']):.1f}%)", 'vs',
              f"{r['unmarked_yes']}/216 ({float(r['unmarked_percent']):.1f}%)")


if __name__ == '__main__':
    main()
