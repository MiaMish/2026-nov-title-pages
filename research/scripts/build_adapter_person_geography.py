#!/usr/bin/env python3
"""Reproduce per-adapter geography with explicit association and item overlap."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'dataset/scripts'))
from adapter_person_geography import load, validate

SOURCE = ROOT / 'research/data/adapter-person-geography'
OUT = ROOT / 'research/results/adapter-person-geography'
ORDER = ['single_city','single_region','two_regions','three_plus_regions','unassessed']
LABELS = ['Single city','Several cities in one region','Exactly two regions','Three or more regions','Full geographical extent unassessed']
EXAMPLES = {
    'single_city':['Johannes de Sacrobosco','Conrad Dasypodius','Niccolò Tartaglia','Pierre Forcadel'],
    'single_region':['Jan Pietersz Dou','Denis Henrion','Federico Commandino'],
    'two_regions':['Jean Magnien','Georges Fournier','Bartolomeo Zamberti'],
    'three_plus_regions':['Claude-François Milliet Dechales','André Tacquet'],
    'unassessed':['Christopher Clavius','Christoph Grienberger'],
}


def write_csv(path, rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--dataset-root',type=Path,default=ROOT/'dataset');args=parser.parse_args()
    ds=args.dataset_root
    scheme,review,regional=load(ds)
    for n in ['scheme','review']:
        if (SOURCE/(n+'.json')).read_bytes() != (ds/'scripts/inputs'/f'adapter_person_geography_{n}_2026-11-26.json').read_bytes():
            raise ValueError('Authored/promoted per-adapter inputs differ')
    names=['items','annotations','persons','places','item_places','item_persons','classification_scheme','annotation_evidence']
    data={n:list(csv.DictReader((ds/'data'/(n+'.csv')).open())) for n in names}
    validate(ds,data)
    adapters=review['adapters'];items={r['item_id']:r for r in data['items']}
    regions={r['region_id']:r['label'] for r in regional['regions']};places={r['place_id']:r['preferred_name'] for r in data['places']}
    counts=Counter();links=Counter();unique=defaultdict(set)
    adapter_rows=[];association_rows=[];example_text={}
    for pid,e in adapters.items():
        value=e['value'];ids=e['item_ids'];counts[value]+=1;links[value]+=len(ids);unique[value].update(ids)
        start=min(int(items[i]['year_start']) for i in ids);end=max(int(items[i]['year_end']) for i in ids)
        adapter_rows.append({'person_id':pid,'name':e['name'],'identity_kind':e['identity_kind'],'value':value,
            'item_count':len(ids),'item_ids':'; '.join(ids),'earliest_year':start,'latest_year':end,
            'cities':'; '.join(sorted(places[p] for p in e['place_ids'])),
            'regions':'; '.join(sorted(regions[r] for r in e['region_ids'])),
            'missing_place_item_ids':'; '.join(e['missing_place_item_ids']),
            'source_reference':'scripts/inputs/adapter_person_geography_review_2026-11-26.json#/adapters/'+pid})
        for i in ids:
            association_rows.append({'person_id':pid,'name':e['name'],'item_id':i,'extent_value':value,
                                     'source_reference':'scripts/inputs/adapter_person_geography_review_2026-11-26.json#/items/'+i})
        if e['name'] in EXAMPLES[value]:
            span=str(start) if start==end else f'{start}–{end}'
            geo='; '.join(sorted(places[p] for p in e['place_ids'])) if value=='single_city' else ', '.join(sorted(regions[r] for r in e['region_ids']))
            example_text[e['name']]=e['name']+': '+geo+' ('+span+')'+('; plus unknown-place s.l_1650' if e['missing_place_item_ids'] else '')
    assert len(adapters)==126 and len(association_rows)==315 and len(review['items'])==278
    assert len({(r['person_id'],r['item_id']) for r in association_rows})==315
    assert len(set().union(*unique.values()))==278
    OUT.mkdir(parents=True,exist_ok=True)
    write_csv(OUT/'adapter_assignments.csv',adapter_rows);write_csv(OUT/'adapter_item_associations.csv',association_rows)
    write_csv(OUT/'item_assignments.csv',[{'item_id':i,'adapter_extent_mapping':json.dumps(m,ensure_ascii=False,sort_keys=True)} for i,m in review['items'].items()])
    rows=[]
    for value,label in zip(ORDER,LABELS):
        rows.append({'printed_in':label,'extent_value':value,'adapter_entities':counts[value],
            'adapter_entities_pct':round(100*counts[value]/len(adapters),1),'adapter_item_associations':links[value],
            'associations_pct':round(100*links[value]/len(association_rows),1),'distinct_items':len(unique[value]),
            'distinct_items_pct_of_278':round(100*len(unique[value])/278,1),
            'selected_examples':'; '.join(example_text[n] for n in EXAMPLES[value])})
    write_csv(OUT/'table.csv',rows)
    md=['| Printed in | Adapter entities | Adapter–item associations | Distinct items¹ | Examples |','|---|---:|---:|---:|---|']
    tex=[r'\begin{table}[htbp]',r'\centering',r'\small',r'\begin{tabularx}{\textwidth}{@{}p{.17\textwidth}rrrX@{}}',r'\toprule',r'Printed in & Adapters & Adapter--item links & Distinct items & Examples \\',r'\midrule']
    for r in rows:
        adapter=f"{r['adapter_entities']} ({r['adapter_entities_pct']:.1f}%)"
        md.append(f"| {r['printed_in']} | {adapter} | {r['adapter_item_associations']} | {r['distinct_items']} | {r['selected_examples']} |")
        text=r['selected_examples'].replace('_',r'\_')
        tex.append(f"{r['printed_in']} & {adapter.replace('%',chr(92)+'%')} & {r['adapter_item_associations']} & {r['distinct_items']} & {text} "+r'\\')
    md += ['| **Overall** | **126 (100%)** | **315** | **278** | |','','¹ Items are deduplicated within rows but can appear in different rows. Row counts sum to 289, not 278. Adapter entities comprise 125 recorded name identities and one author-defined unidentified Basel group.']
    (OUT/'table.md').write_text('\n'.join(md)+'\n')
    tex += [r'\midrule',r'Overall & 126 (100\%) & 315 & 278 & \\',r'\bottomrule',r'\end{tabularx}',r'\caption[Printing geography by recorded adapter.]{Printing geography by recorded adapter identity, pooling joint profiles over 278 active \emph{Elements} items. The 126 entities comprise 125 recorded name identities and one scoped unidentified Basel group; no new authority disambiguation is claimed. Adapter percentages use 126. The 315 adapter--item associations count shared items once per credited adapter. Distinct items are deduplicated within each row, but rows overlap (289 row memberships over 278 distinct items). Full extent is unassessed for Clavius and Grienberger because the place of their associated s.l. circa 1650 item is unknown; other known places remain recorded. Retained reprints count separately; temporary holds are excluded.}',r'\label{tab:adapter-person-geography}',r'\end{table}']
    (OUT/'table.tex').write_text('\n'.join(tex)+'\n')
    summary={'category_id':scheme['category_id'],'active_elements_items':278,'adapter_entities':len(adapters),
        'recorded_name_identities':sum(e['identity_kind']=='recorded_name' for e in adapters.values()),
        'unidentified_groups':sum(e['identity_kind']=='unidentified_group' for e in adapters.values()),
        'adapter_item_associations':len(association_rows),'entity_counts':dict(counts),'association_counts':dict(links),
        'distinct_items_per_row':{v:len(unique[v]) for v in ORDER},'row_item_memberships':sum(len(v) for v in unique.values()),
        'cross_row_item_ids':sorted(i for i,m in review['items'].items() if len(set(m.values()))>1),
        'input_sha256':{str(Path('dataset/data')/(n+'.csv')):hashlib.sha256((ds/'data'/(n+'.csv')).read_bytes()).hexdigest() for n in names}}
    (OUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='input_sha256'},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
