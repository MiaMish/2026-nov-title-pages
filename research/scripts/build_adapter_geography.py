#!/usr/bin/env python3
"""Build traceable adapter-profile geography table from current release metadata."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'dataset/scripts'))
from adapter_geography import calculate, check_review, validate

SOURCE = ROOT / 'research/data/adapter-geography'
OUT = ROOT / 'research/results/adapter-geography'
ORDER = ['single_city', 'single_region', 'two_regions', 'three_plus_regions', 'unassessed']
LABELS = ['Single city', 'Several cities in one region', 'Exactly two regions', 'Three or more regions', 'Geographical extent unassessed']
EXAMPLES = [
    'Sacrobosco in Paris; Dasypodius in Strasbourg; Tartaglia in Venice; Forcadel in Paris',
    'Dou in the Low Countries; Henrion in France; Commandino/Spacciuoli in Italy',
    'Magnien/Gracile in France and the German lands; Clavius in Italy and the German lands; Tacquet in the Low Countries and Italy',
    'Dechales in France, England, the Low Countries and the Swiss lands',
    'Clavius/Grienberger profile: Rome 1629 and 1655 are known; s.l_1650 has an unknown printing place',
]
EXAMPLE_PROFILES = {
    'single_city': ['Johannes de Sacrobosco', 'Conrad Dasypodius', 'Niccolò Tartaglia', 'Pierre Forcadel'],
    'single_region': ['Jan Pietersz Dou', 'Denis Henrion', 'Federico Commandino, Valerio Spacciuoli'],
    'two_regions': ['Jean Magnien, Étienne Gracile', 'Christopher Clavius', 'André Tacquet'],
    'three_plus_regions': ['Claude-François Milliet Dechales'],
}


def write_csv(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader(); w.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dataset-root', type=Path, default=ROOT / 'dataset', help='Use an isolated staged package for pre-promotion validation.')
    args = parser.parse_args()
    dataset = args.dataset_root
    scheme, review = [json.loads((SOURCE / (n + '.json')).read_text()) for n in ['scheme', 'review']]
    for n in ['scheme', 'review']:
        if (SOURCE / (n + '.json')).read_bytes() != (dataset / 'scripts/inputs' / ('adapter_geography_' + n + '_2026-11-26.json')).read_bytes():
            raise ValueError('Authored and promoted adapter geography inputs differ')
    names = ['items', 'annotations', 'item_persons', 'item_places', 'places', 'classification_scheme', 'annotation_evidence', 'title_pages']
    tables = {n: list(csv.DictReader((dataset / 'data' / (n + '.csv')).open())) for n in names}
    result = check_review(tables, scheme, review)
    validate(dataset, tables)
    profiles, assignments = result['profiles'], result['items']
    pc = Counter(p['value'] for p in profiles.values()); ic = Counter(e['value'] for e in assignments.values())
    region_names = {r['region_id']: r['label'] for r in scheme['regions']}
    place_names = {r['place_id']: r['preferred_name'] for r in tables['places']}
    by_label = {p['profile_label']: p for p in profiles.values()}
    for value, labels in EXAMPLE_PROFILES.items():
        for label in labels:
            if by_label[label]['value'] != value:
                raise ValueError('Selected example category differs: ' + label)
    assert sum(pc.values()) == len(profiles) == 120
    assert sum(ic.values()) == len(assignments) == 278
    assert sum(len(p['item_ids']) for p in profiles.values()) == 278
    OUT.mkdir(parents=True, exist_ok=True)
    items = {r['item_id']: r for r in tables['items']}
    def year_range(profile):
        return (min(int(items[i]['year_start']) for i in profile['item_ids']),
                max(int(items[i]['year_end']) for i in profile['item_ids']))
    profile_rows = []
    for p in profiles.values():
        earliest, latest = year_range(p)
        profile_rows.append({'profile_id': p['profile_id'], 'profile_label': p['profile_label'], 'value': p['value'],
            'items': len(p['item_ids']), 'earliest_year': earliest, 'latest_year': latest, 'item_ids': '; '.join(p['item_ids']),
            'city_count': len(p['place_ids']), 'cities': '; '.join(sorted(place_names[c] for c in p['place_ids'])),
            'region_count': len(p['region_ids']), 'regions': '; '.join(sorted(region_names[r] for r in p['region_ids'])),
            'source_reference': 'scripts/inputs/adapter_geography_review_2026-11-26.json#/profiles/' + p['profile_id']})
    write_csv(OUT / 'profile_assignments.csv', profile_rows)
    item_rows = []
    for i, e in assignments.items():
        item_rows.append({'item_id': i, **e, 'source_reference': 'scripts/inputs/adapter_geography_review_2026-11-26.json#/items/' + i})
    write_csv(OUT / 'item_assignments.csv', item_rows)
    write_csv(OUT / 'place_regions.csv', [{**r, 'region_label': region_names[r['region_id']]} for r in scheme['place_regions']])
    rows = []
    for value, label, examples in zip(ORDER, LABELS, EXAMPLES):
        if value in EXAMPLE_PROFILES:
            phrases = examples.split('; ')
            selected = EXAMPLE_PROFILES[value]
            if len(phrases) != len(selected):
                raise ValueError('Example phrases and profile labels differ')
            dated = []
            for phrase, profile_label in zip(phrases, selected):
                earliest, latest = year_range(by_label[profile_label])
                span = str(earliest) if earliest == latest else f'{earliest}–{latest}'
                dated.append(f'{phrase} ({span})')
            examples = '; '.join(dated)
        rows.append({'printed_in': label, 'category_value': value, 'adapter_profiles': pc[value],
                     'adapter_profiles_pct': round(100 * pc[value] / len(profiles), 1),
                     'items': ic[value], 'items_pct': round(100 * ic[value] / len(assignments), 1),
                     'selected_examples': examples})
    write_csv(OUT / 'table.csv', rows)
    table = ['| Printed in | Adapter profiles | Items | Selected examples |', '|---|---:|---:|---|']
    tex = [r'\begin{table}[htbp]', r'\centering', r'\small', r'\begin{tabular}{p{.20\linewidth}rrp{.47\linewidth}}', r'\toprule', r'Printed in & Adapter profiles & Items & Selected examples \\', r'\midrule']
    for r in rows:
        pd = f"{r['adapter_profiles']} ({r['adapter_profiles_pct']:.1f}%)" if r['adapter_profiles'] else '—'
        item = f"{r['items']} ({r['items_pct']:.1f}%)"
        table.append(f"| {r['printed_in']} | {pd} | {item} | {r['selected_examples']} |")
        # Raw item IDs with underscores are a footnote inventory, not prose examples.
        ex = r['selected_examples'] if r['category_value'] != 'unassessed' else 'Clavius/Grienberger profile includes an item with unknown printing place'
        tex.append(f"{r['printed_in']} & {pd.replace('%', chr(92)+'%')} & {item.replace('%', chr(92)+'%')} & {ex} " + r'\\')
    table.append(f'| **Total** | **{len(profiles)} (100%)** | **{len(assignments)} (100%)** | |')
    (OUT / 'table.md').write_text('\n'.join(table) + '\n')
    tex += [r'\midrule', f'Total & {len(profiles)} (100'+r'\%) & 278 (100\%) & \\', r'\bottomrule', r'\end{tabular}',
            r'\caption[Geographical extent of adapter profiles.]{Geographical extent of complete literal adapter profiles in the 278 active \emph{Elements} items. Joint profiles remain joint. Profile percentages use 120 profiles; item percentages use all 278 items. All items have a profile after explicit author assignments, including one scoped unidentified Basel profile. One profile containing three items has incomplete printing-place coverage, because the place of s.l. circa 1650 is unknown; its full geographical extent remains unassessed. The places of its two Rome items remain recorded. The fixed broad study regions are analytical groupings, not dated political borders. Items inherit the geographical extent of their own profile across the active corpus; no direction of circulation or textual genealogy is inferred. Retained reprints count separately; temporary holds are excluded.}',
            r'\label{tab:adapter-profile-geography}', r'\end{table}']
    (OUT / 'table.tex').write_text('\n'.join(tex) + '\n')
    summary = {'category_id': scheme['category_id'], 'active_elements_items': len(assignments), 'adapter_profiles': len(profiles),
               'profiled_items': sum(bool(e['profile_id']) for e in assignments.values()), 'unassessed_geography_item_ids': sorted(i for i,e in assignments.items() if e['value']=='unassessed'), 'missing_profile_item_ids': sorted(i for i,e in assignments.items() if not e['profile_id']),
               'profile_counts': dict(pc), 'item_counts': dict(ic), 'study_regions': len(scheme['regions']), 'mapped_places': len(scheme['place_regions']),
               'input_sha256': {str(Path('dataset/data') / (n + '.csv')): hashlib.sha256((dataset / 'data' / (n + '.csv')).read_bytes()).hexdigest() for n in names},
               'authored_input_sha256': {n: hashlib.sha256((SOURCE / (n + '.json')).read_bytes()).hexdigest() for n in ['scheme', 'review']}}
    (OUT / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k:v for k,v in summary.items() if not k.endswith('sha256')}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
