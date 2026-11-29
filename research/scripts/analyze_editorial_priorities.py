#!/usr/bin/env python3
"""Temporal associations of existing indicators; no inference of reader demand."""
import csv
import hashlib
import json
from collections import Counter,defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import norm

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'research/results/editorial-priorities'
INPUTS=['dataset/data/items.csv','dataset/data/annotations.csv','dataset/data/item_persons.csv',
        'research/data/ancient-authority/review.json']
CATS=['tp_restoration_claim','tp_philological_method','tp_ease','tp_brevity',
      'tp_commentary_explanation','tp_practical_application',
      'tp_ancient_scholar_authority','claim_novelty_modernity_invention']


def read(p):return list(csv.DictReader((ROOT/p).open()))


def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def fit(rows):
    # Publication year in centuries; ordinary logistic likelihood, with a
    # recorded-adapter-profile cluster sandwich sensitivity for repeated items.
    x=np.column_stack([np.ones(len(rows)),[(r['year']-1600)/100 for r in rows]])
    y=np.array([r['value']=='yes' for r in rows],dtype=float)
    if not 0<y.sum()<len(y):
        return dict(n=len(rows),yes=int(y.sum()),adapter_profile_clusters=len({r['cluster'] for r in rows}),
            model_status='not estimable: outcome constant',odds_ratio_per_century=None,
            cluster_95_ci_low=None,cluster_95_ci_high=None,cluster_wald_p=None,ordinary_wald_p=None)
    def fun(b):return float(np.sum(np.logaddexp(0,x@b)-y*(x@b)))
    def jac(b):return x.T@(expit(x@b)-y)
    res=minimize(fun,np.array([np.log((y.sum()+.5)/(len(y)-y.sum()+.5)),0.]),jac=jac,method='BFGS',options={'gtol':1e-8})
    if np.max(np.abs(jac(res.x)))>1e-5:raise ValueError('Logistic trend did not converge')
    p=expit(x@res.x);bread=np.linalg.inv(x.T@((p*(1-p))[:,None]*x))
    grouped=defaultdict(lambda:np.zeros(2))
    for r,score in zip(rows,x*(y-p)[:,None]):grouped[r['cluster']]+=score
    g,n=len(grouped),len(rows)
    meat=sum(np.outer(s,s) for s in grouped.values())
    cov=bread@meat@bread*(g/(g-1))*((n-1)/(n-2))
    se=float(np.sqrt(cov[1,1]));beta=float(res.x[1]);z=beta/se
    return dict(n=n,yes=int(y.sum()),adapter_profile_clusters=g,model_status='estimated',
        odds_ratio_per_century=float(np.exp(beta)),cluster_95_ci_low=float(np.exp(beta-1.96*se)),
        cluster_95_ci_high=float(np.exp(beta+1.96*se)),cluster_wald_p=float(2*norm.sf(abs(z))),
        ordinary_wald_p=float(2*norm.sf(abs(beta/np.sqrt(bread[1,1])))))


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    items={r['item_id']:r for r in read(INPUTS[0])}
    ann={(r['item_id'],r['category_id']):r['value'] for r in read(INPUTS[1])}
    active={k for k in items if ann.get((k,'in_comparison_1482_1705'))=='yes'}
    assert len(active)==775
    authority=json.loads((ROOT/INPUTS[3]).read_text())['items']
    for k,r in authority.items():ann[k,'tp_ancient_scholar_authority']=r['value']
    adapters=defaultdict(set)
    for r in read(INPUTS[2]):
        if r['relationship_type']=='adapter':adapters[r['item_id']].add(r['person_id'])
    rows=[]
    for k in sorted(active):
        year=int(items[k]['year_start'])
        period='1482–1549' if year<1550 else '1550–1599' if year<1600 else '1600–1649' if year<1650 else '1650–1705'
        cluster='|'.join(sorted(adapters[k])) or 'unidentified:'+k
        for c in CATS:
            rows.append(dict(item_id=k,corpus=items[k]['bibliographic_category'],year=year,period=period,
                category_id=c,value=ann.get((k,c),'unassessed'),cluster=cluster))
    write('item_indicator_inventory.csv',rows)
    table=[];tests=[]
    for scope in ['Elements','other mathematical book']:
        for c in CATS:
            selected=[r for r in rows if r['corpus']==scope and r['category_id']==c]
            for period in ['1482–1549','1550–1599','1600–1649','1650–1705']:
                counts=Counter(r['value'] for r in selected if r['period']==period)
                n=counts['yes']+counts['no']
                table.append(dict(corpus=scope,category_id=c,period=period,total=sum(counts.values()),
                    yes=counts['yes'],no=counts['no'],uncertain_or_unknown=counts['uncertain']+counts['unknown'],
                    unassessed=counts['unassessed'],binary_n=n,yes_percent=round(100*counts['yes']/n,3) if n else ''))
            binary=[r for r in selected if r['value'] in {'yes','no'}]
            result=fit(binary)
            tests.append(dict(corpus=scope,category_id=c,provenance='historical_keyword_marker' if c.startswith('claim_') else 'source_reviewed',**result,bh_q=None if result['cluster_wald_p'] is None else 1.))
    ordered=sorted([r for r in tests if r['cluster_wald_p'] is not None],key=lambda r:r['cluster_wald_p']);q=1.
    for rank in range(len(ordered),0,-1):
        row=ordered[rank-1];q=min(q,row['cluster_wald_p']*len(ordered)/rank);row['bh_q']=q
    write('by_period.csv',table);write('exploratory_trends.csv',tests)
    coexist=[]
    for scope in ['Elements','other mathematical book']:
        for period in ['1482–1549','1550–1599','1600–1649','1650–1705']:
            ids={r['item_id'] for r in rows if r['corpus']==scope and r['period']==period}
            rest={k for k in ids if ann.get((k,'tp_restoration_claim'))=='yes'}
            ease={k for k in ids if ann.get((k,'tp_ease'))=='yes'}
            brief={k for k in ids if ann.get((k,'tp_brevity'))=='yes'}
            coexist.append(dict(corpus=scope,period=period,restoration_yes=len(rest),
                restoration_and_ease=len(rest&ease),restoration_and_brevity=len(rest&brief),
                restoration_and_ease_or_brevity=len(rest&(ease|brief))))
    write('coexisting_claims.csv',coexist)
    (OUT/'provenance.json').write_text(json.dumps(dict(inputs_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
        unit='Active item; retained reprints counted separately; fixed holds excluded',
        rates='yes/(yes+no), uncertain/unknown/unassessed excluded and shown separately',
        trend='Exploratory logistic slope per century, two-sided Wald test; sandwich errors clustered by literal complete adapter-person-ID profile (joint profiles kept joint); no-adapter items singleton clusters; finite-cluster correction.',
        multiplicity='BH across the 15 estimable corpus-category trend tests of 16 displayed models; constant outcomes have no test. Historical novelty separately labelled.',
        limits='Not causal; profiles are recorded associations, not verified independent textual families. Sparse restoration/philological positives make inference fragile. No adjustment for print-place/language composition; known language metadata discrepancies remain flagged separately. Presence is not title-page salience or reader demand. Innovation is a historical keyword marker, not a newly reviewed innovation category.'),indent=2)+'\n')
    for r in tests:
        if r['corpus']=='Elements': print(r['category_id'],'OR',round(r['odds_ratio_per_century'],3),'p',round(r['cluster_wald_p'],5),'q',round(r['bh_q'],5))


if __name__=='__main__':main()
