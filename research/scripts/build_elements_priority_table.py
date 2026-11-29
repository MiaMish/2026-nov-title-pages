#!/usr/bin/env python3
"""Seven reviewed Elements indicators: period counts, totals and trend tests."""
import csv
import hashlib
import json
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'research/results/editorial-priorities/seven-indicators'
INPUTS=['dataset/data/items.csv','dataset/data/annotations.csv','dataset/data/item_persons.csv']
CATEGORIES=[('tp_restoration_claim','Restoration'),('tp_philological_method','Philological method'),
    ('tp_ease','Clarity/ease'),('tp_brevity','Brevity'),
    ('tp_commentary_explanation','Commentary/explanation'),
    ('tp_practical_application','Practical application'),
    ('tp_ancient_scholar_authority','Ancient scholarly authority')]
PERIODS=['1482–1549','1550–1599','1600–1649','1650–1705']


def read(p):return list(csv.DictReader((ROOT/p).open()))


def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def cell(y,n):return f'{y}/{n} ({100*y/n:.1f}%)'


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}
    items={r['item_id']:r for r in read(INPUTS[0])}
    ann={(r['item_id'],r['category_id']):r['value'] for r in read(INPUTS[1])}
    ids={k for k in items if items[k]['bibliographic_category']=='Elements' and ann.get((k,'in_comparison_1482_1705'))=='yes'}
    assert len(ids)==278
    assessed={k for k in ids if ann.get((k,'tp_ease')) in {'yes','no','uncertain'}}
    assert len(assessed)==272
    def period(k):
        year=int(items[k]['year_start'])
        return PERIODS[0] if year<1550 else PERIODS[1] if year<1600 else PERIODS[2] if year<1650 else PERIODS[3]
    scopes={p:{k for k in ids if period(k)==p} for p in PERIODS};scopes['All periods']=ids
    long=[];wide=[]
    for p,ks in scopes.items():
        row={'Period':p}
        for cat,label in CATEGORIES:
            c=Counter(ann.get((k,cat),'unassessed') for k in ks);n=c['yes']+c['no']
            row[label]=cell(c['yes'],n)
            long.append(dict(period=p,category_id=cat,label=label,total_items=len(ks),
                assessed=c['yes']+c['no']+c['uncertain'],yes=c['yes'],no=c['no'],
                uncertain=c['uncertain'],unassessed=c['unassessed'],binary_n=n,
                percent=f'{100*c["yes"]/n:.1f}'))
        row['Total assessed title pages']=len(ks&assessed);wide.append(row)
    write('period_table.csv',wide);write('counts_and_rates.csv',long)
    transposed=[dict(Indicator=label,**{p:next(r for r in wide if r['Period']==p)[label] for p in PERIODS},
                    Total=wide[-1][label]) for cat,label in CATEGORIES]
    write('indicator_table.csv',transposed)
    spec=importlib.util.spec_from_file_location('priority_trends',ROOT/'research/scripts/analyze_editorial_priorities.py')
    model=importlib.util.module_from_spec(spec);spec.loader.exec_module(model)
    adapters=defaultdict(set)
    for r in read(INPUTS[2]):
        if r['relationship_type']=='adapter':adapters[r['item_id']].add(r['person_id'])
    tests=[]
    for cat,label in CATEGORIES:
        records=[dict(item_id=k,year=int(items[k]['year_start']),value=ann[k,cat],
            cluster='|'.join(sorted(adapters[k])) or 'unidentified:'+k)
            for k in sorted(ids) if ann.get((k,cat)) in {'yes','no'}]
        result=model.fit(records)
        assert result['model_status']=='estimated'
        tests.append(dict(category_id=cat,label=label,**result,bh_q_seven=1.,supported_trend=''))
    ordered=sorted(tests,key=lambda r:r['cluster_wald_p']);q=1.
    for rank in range(7,0,-1):
        r=ordered[rank-1];q=min(q,r['cluster_wald_p']*7/rank);r['bh_q_seven']=q
        r['supported_trend']=('Increase' if r['odds_ratio_per_century']>1 else 'Decrease') if q<.05 else 'No statistically supported direction'
    write('trend_tests.csv',tests)
    # Direct agreement with the previously fitted models; only the declared
    # multiple-testing family changes from the wider scan to these seven.
    old={r['category_id']:r for r in read('research/results/editorial-priorities/exploratory_trends.csv') if r['corpus']=='Elements'}
    for r in tests:
        assert abs(r['cluster_wald_p']-float(old[r['category_id']]['cluster_wald_p']))<1e-9
    tex=[r'\begin{table}[htbp]',r'\centering',r'\small',
        r'\caption{Editorial claims advertised on Elements title pages, by publication period.}',
        r'\label{tab:elements-priorities-periods}',r'\resizebox{\textwidth}{!}{%',
        r'\begin{tabular}{lrrrrr}',r'\toprule',
        r'Indicator & 1482--1549 & 1550--1599 & 1600--1649 & 1650--1705 & Total \\',r'\midrule']
    for row in transposed:
        tex.append(' & '.join([row['Indicator']]+[row[p].replace('%',r'\%') for p in PERIODS]+[row['Total'].replace('%',r'\%')])+r' \\')
    tex += [r'\midrule',r'Assessed title pages & 30 & 60 & 81 & 101 & 272 \\',r'\bottomrule',r'\end{tabular}}',
        r'\smallskip',r'\parbox{\linewidth}{\footnotesize Cells show positive decisions divided by yes-plus-no decisions, followed by the percentage. Uncertain decisions are excluded from each indicator denominator; six unassessed active Elements items are excluded. Categories overlap. Retained reprints count separately. Total combines all periods, not the overlapping categories. The table uses current metadata-defined Elements membership.}',r'\end{table}','']
    (OUT/'table.tex').write_text('\n'.join(tex))
    (OUT/'provenance.json').write_text(json.dumps(dict(inputs_sha256=hashes,
        active_elements=278,assessed_elements=272,period_assessed=[30,60,81,101],
        rates='yes/(yes+no); uncertain excluded explicitly; n/N shown',
        total_column='All periods for indicator_table.csv/table.tex; assessed pages in period_table.csv; categories are never summed',
        tests='Two-sided publication-year logistic trend with adapter-profile cluster sandwich errors; same fitted models as prior analysis',
        multiple_testing='BH across these seven reviewed Elements indicators only; earlier wider-scan q-values retained separately and not overwritten',
        limitation='Associations across the complete time range, not necessarily monotonic changes in each period; no city/language adjustment, no causal or actual reader-demand inference.'),indent=2)+'\n')
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    for r in tests:print(r['label'],r['supported_trend'],'p=',round(r['cluster_wald_p'],5),'q=',round(r['bh_q_seven'],5))


if __name__=='__main__':main()
