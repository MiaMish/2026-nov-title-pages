#!/usr/bin/env python3
"""Exploratory tabulations of existing reviewed Jesuit affiliations; research only."""
import csv
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/jesuit-affiliation'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/data/item_places.csv', 'dataset/data/places.csv',
          'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json',
          'research/data/adapter-geography/scheme.json',
          'dataset/data/persons.csv', 'dataset/data/item_persons.csv']


def read(p):
    return list(csv.DictReader((ROOT / p).open()))


def write(name, rows):
    if rows:
        with (OUT / name).open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    annotations = read(INPUTS[1])
    active = {r['item_id'] for r in annotations if r['category_id'] == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    held = set(json.loads((ROOT / INPUTS[5]).read_text())['item_ids'])
    assert len(active) == 775 and not active & held
    decisions = {r['item_id']: r for r in annotations if r['category_id'] == 'tp_jesuit_affiliation'}
    scheme = json.loads((ROOT / INPUTS[6]).read_text())
    region_names = {r['region_id']: r['label'] for r in scheme['regions']}
    regions = {r['place_id']: region_names[r['region_id']] for r in scheme['place_regions']}
    # Explicit exploratory extension for other-mathematics printing centres.
    # Same broad study conventions; no dated political boundaries are inferred.
    extensions = {
        'France': 'Tours|Bordeaux|Toul|Toulouse|Pont-à-Mousson|Dijon|La Flèche|Poitiers|Reims|Caen',
        'Italy': 'Turin|Brescia|Ravenna|Cremona',
        'Low Countries': 'Dordrecht|Middelburg|Franeker|Leeuwarden|Haarlem|Vlissingen|Delft',
        'German lands': 'Jena|Heidelberg|Hanau|Herborn|Ulm|Simmern|Innsbruck|Altdorf|Rees',
        'Swiss lands': 'Zurich', 'Iberia': 'Valencia|Salamanca', 'Scotland': 'Edinburgh',
    }
    extension_map = {p: region for region, names in extensions.items() for p in names.split('|')}
    places = {r['place_id']: r['preferred_name'] for r in read(INPUTS[3])}
    mapping = []
    for pid, name in places.items():
        region = regions.get(pid, extension_map.get(name, 'Unmapped'))
        regions[pid] = region
        mapping.append(dict(place_id=pid, city=name, region=region,
                            mapping_source='existing fixed study map' if pid in {r['place_id'] for r in scheme['place_regions']} else 'exploratory research extension' if name in extension_map else 'unmapped; no inference'))
    write('region_mapping.csv', mapping)
    item_places = defaultdict(set)
    for r in read(INPUTS[2]):
        if r['relationship_type'] == 'printing_place':
            item_places[r['item_id']].add(r['place_id'])
    review = json.loads((ROOT / INPUTS[4]).read_text())['items']
    inventory = []
    for r in read(INPUTS[0]):
        k = r['item_id']
        if k not in active:
            continue
        year = int(r['year_start'])
        assert r['year_start'] == r['year_end']
        ps = item_places[k]
        decision = decisions.get(k, {})
        value = decision.get('value', 'unassessed')
        detail = review.get(k, {}).get('decisions', {}).get('jesuit_affiliation', {})
        if value != 'unassessed':
            assert detail['value'] == value
        inventory.append(dict(item_id=k, corpus=r['bibliographic_category'], year=year,
            decade=f'{year//10*10}s', period='Before 1550' if year < 1550 else '1550–1599' if year < 1600 else '1600–1649' if year < 1650 else '1650–1705',
            language=', '.join(sorted(set(s.strip() for s in r['languages'].split(',') if s.strip()))) or 'Unknown',
            city='; '.join(sorted(places[p] for p in ps)) or 'Unknown',
            region='; '.join(sorted(set(regions[p] for p in ps))) or 'Unknown',
            value=value, evidence=detail.get('evidence', {}).get('wording', ''),
            source_reference=decision.get('source_reference', '')))
    assert Counter(r['corpus'] for r in inventory) == {'Elements': 278, 'other mathematical book': 497}
    assert Counter(r['value'] for r in inventory) == {'yes': 90, 'no': 672, 'unassessed': 13}
    write('item_inventory.csv', inventory)
    people = {r['person_id']: r['preferred_name'] for r in read(INPUTS[7])}
    adapters = defaultdict(set)
    for r in read(INPUTS[8]):
        if r['relationship_type'] == 'adapter':
            adapters[r['item_id']].add(people[r['person_id']])
    write('positive_adapters.csv', [dict(item_id=r['item_id'], corpus=r['corpus'],
        language=r['language'], city=r['city'], year=r['year'],
        recorded_adapters='; '.join(sorted(adapters[r['item_id']])))
        for r in inventory if r['value'] == 'yes'])
    dims = ['language', 'decade', 'period', 'city', 'region']
    combinations = [(d,) for d in dims] + [ds for ds in itertools.combinations(dims, 2)
        if ds not in [('decade', 'period'), ('city', 'region')]] + [('decade', 'city', 'language'), ('decade', 'region', 'language')]
    tables = []
    for scope in ['All active', 'Elements', 'other mathematical book']:
        population = [r for r in inventory if scope == 'All active' or r['corpus'] == scope]
        binary_all = sum(r['value'] in {'yes', 'no'} for r in population)
        yes_all = sum(r['value'] == 'yes' for r in population)
        for dimensions in combinations:
            groups = defaultdict(Counter)
            for r in population:
                groups[tuple(r[d] for d in dimensions)][r['value']] += 1
            for key, c in sorted(groups.items()):
                n, y = c['yes'] + c['no'], c['yes']
                p = float(fisher_exact([[y, n-y], [yes_all-y, binary_all-n-yes_all+y]]).pvalue) if n and n < binary_all else 1.0
                tables.append(dict(scope=scope, dimensions='+'.join(dimensions), group=' | '.join(key), total=sum(c.values()),
                    yes=y, no=c['no'], uncertain=c['uncertain'], unassessed=c['unassessed'], assessed=n,
                    percent=round(100*y/n, 2) if n else '', fisher_p=p, bh_q=1.0))
    # Global BH across all scanned groups with >=10 assessed; complements overlap.
    eligible = sorted([r for r in tables if r['assessed'] >= 10], key=lambda r: r['fisher_p'])
    q = 1.0
    for rank in range(len(eligible), 0, -1):
        r = eligible[rank-1]
        q = min(q, r['fisher_p']*len(eligible)/rank)
        r['bh_q'] = q
    write('all_groups.csv', tables)
    for dimension in dims:
        write('by_'+dimension+'.csv', [r for r in tables if r['dimensions'] == dimension])
    write('exploratory_flags.csv', sorted([r for r in eligible if r['bh_q'] < .05], key=lambda r:r['bh_q']))
    provenance = dict(inputs_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
                      active_items=775, decisions=dict(Counter(r['value'] for r in inventory)),
                      exploratory_tests_ge_10=len(eligible), unmapped_items=[r['item_id'] for r in inventory if 'Unmapped' in r['region']])
    (OUT/'provenance.json').write_text(json.dumps(provenance, indent=2)+'\n')
    plot(tables)
    print(json.dumps(provenance, indent=2))


def plot(tables):
    import os
    import tempfile
    os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'jesuit-mpl'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={'width_ratios': [1, 1.5]})
    colors = ['#176b87', '#bd5835']
    languages = ['Latin', 'English', 'French', 'Italian', 'Spanish', 'Dutch', 'German']
    for j, scope in enumerate(['Elements', 'other mathematical book']):
        lookup = {r['group']: r for r in tables if r['scope'] == scope and r['dimensions'] == 'language'}
        for i, language in enumerate(languages):
            r = lookup[language]
            y = i + (j-.5)*.28
            ax.scatter(r['percent'], y, color=colors[j], s=45)
            ax.text(r['percent']+1.5, y, f"{r['yes']}/{r['assessed']}", va='center', fontsize=9, color=colors[j])
        decades = sorted([r for r in tables if r['scope'] == scope and r['dimensions'] == 'decade' and r['assessed']], key=lambda r:r['group'])
        bx.plot([int(r['group'][:-1]) for r in decades], [r['percent'] for r in decades],
                color=colors[j], marker='o', markersize=4, linewidth=1.8,
                label='Elements' if j == 0 else 'Other mathematics')
    ax.set(yticks=range(len(languages)), yticklabels=languages, xlim=(-2, 66),
           xlabel='Marked / assessed (%)', title='Language groups (exclusive metadata labels)')
    ax.invert_yaxis()
    bx.set(xticks=range(1480, 1710, 20), ylim=(-2, 52), ylabel='Marked / assessed (%)',
           xlabel='Decade start (1700 covers 1700–1705)', title='Decadal visibility')
    bx.tick_params(axis='x', rotation=45)
    bx.legend(frameon=False)
    for a in [ax, bx]:
        a.spines[['top', 'right']].set_visible(False)
        a.grid(axis='x' if a == ax else 'y', alpha=.18)
    fig.suptitle('Explicit Jesuit affiliation on title leaves', fontsize=16)
    fig.text(.5, .015, '762 assessed active items; 13 unassessed excluded. Retained reprints count separately. Small groups fluctuate.', ha='center', fontsize=10)
    fig.tight_layout(rect=(0,.05,1,.93))
    for ext in ['png', 'svg']:
        fig.savefig(OUT / f'language_and_decades.{ext}', dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    main()
