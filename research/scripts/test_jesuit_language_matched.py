#!/usr/bin/env python3
"""Exact year-place conditional comparison of Jesuit marking in Elements."""
import csv
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/jesuit-language-matched'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/data/item_places.csv', 'dataset/data/places.csv',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
VERNACULAR = {'French', 'Italian', 'Spanish', 'English', 'German', 'Dutch'}


def read(p):
    return list(csv.DictReader((ROOT/p).open()))


def write(name, rows):
    with (OUT/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}
    annotations = read(INPUTS[1])
    ann = {(r['item_id'], r['category_id']): r['value'] for r in annotations}
    assert len(ann) == len(annotations)
    active = {k for (k, c), v in ann.items() if c == 'in_comparison_1482_1705' and v == 'yes'}
    held = set(json.loads((ROOT/INPUTS[4]).read_text())['item_ids'])
    assert len(active) == 775 and not active & held
    places = {r['place_id']: r['preferred_name'] for r in read(INPUTS[3])}
    ip = defaultdict(set)
    for r in read(INPUTS[2]):
        if r['relationship_type'] == 'printing_place':
            ip[r['item_id']].add(r['place_id'])
    inventory, groups = [], defaultdict(list)
    for item in read(INPUTS[0]):
        k = item['item_id']
        if k not in active or item['bibliographic_category'] != 'Elements':
            continue
        ls = {s.strip() for s in item['languages'].split(',') if s.strip()}
        lang = 'Latin' if ls == {'Latin'} else 'Vernacular' if ls and ls <= VERNACULAR else 'Excluded language combination'
        value = ann.get((k, 'tp_jesuit_affiliation'), 'unassessed')
        year_ok = bool(item['year_start']) and item['year_start'] == item['year_end']
        ps = tuple(sorted(ip[k]))
        eligible = lang in {'Latin', 'Vernacular'} and value in {'yes', 'no'} and year_ok and bool(ps)
        row = dict(item_id=k, year=item['year_start'], city='; '.join(sorted(places[p] for p in ps)),
                   languages=item['languages'], language_group=lang, jesuit_affiliation=value,
                   eligible=eligible, matched=False, informative_stratum=False)
        inventory.append(row)
        if eligible:
            groups[(int(item['year_start']), ps)].append(row)
    assert len(inventory) == 278
    strata, components = [], []
    mh_num = mh_den = 0
    observed = 0
    for (year, ps), records in sorted(groups.items()):
        if {r['language_group'] for r in records} != {'Latin', 'Vernacular'}:
            continue
        c = Counter((r['language_group'], r['jesuit_affiliation']) for r in records)
        a, b = c['Latin', 'yes'], c['Latin', 'no']
        cc, d = c['Vernacular', 'yes'], c['Vernacular', 'no']
        n, nlatin, positive = a+b+cc+d, a+b, a+cc
        lo, hi = max(0, positive-(cc+d)), min(nlatin, positive)
        informative = hi > lo
        for r in records:
            r['matched'] = True
            r['informative_stratum'] = informative
        component = {x: math.comb(nlatin, x)*math.comb(cc+d, positive-x) for x in range(lo, hi+1)}
        assert sum(component.values()) == math.comb(n, positive)
        components.append(component)
        observed += a
        mh_num += a*d/n
        mh_den += b*cc/n
        strata.append(dict(year=year, city='; '.join(sorted(places[p] for p in ps)),
            latin_yes=a, latin_no=b, vernacular_yes=cc, vernacular_no=d,
            informative=informative, item_ids='; '.join(r['item_id'] for r in records)))
    weights = {0: 1}
    for component in components:
        nxt = defaultdict(int)
        for x, wx in weights.items():
            for y, wy in component.items():
                nxt[x+y] += wx*wy
        weights = dict(nxt)
    # Independent direct enumeration cross-checks the convolution, including
    # unequal 2:1 language groups; no arbitrary pair selection or duplication.
    brute = Counter()
    for outcomes in itertools.product(*(list(c.items()) for c in components)):
        brute[sum(x for x, w in outcomes)] += math.prod(w for x, w in outcomes)
    assert dict(brute) == weights
    total = sum(weights.values())
    upper = Fraction(sum(w for x, w in weights.items() if x >= observed), total)
    two = Fraction(sum(w for x, w in weights.items() if w <= weights[observed]), total)
    support = np.array(sorted(weights))
    logweights = np.log(np.array([weights[x] for x in support], dtype=float))

    def probabilities(log_or):
        z = logweights + log_or*support
        return np.exp(z-logsumexp(z))

    estimate = math.exp(brentq(lambda z: np.dot(support, probabilities(z))-observed, -40, 40))
    low = math.exp(brentq(lambda z: probabilities(z)[support >= observed].sum()-.025, -40, 40))
    high = math.exp(brentq(lambda z: probabilities(z)[support <= observed].sum()-.025, -40, 40))
    matched = [r for r in inventory if r['matched']]
    counts = Counter((r['language_group'], r['jesuit_affiliation']) for r in matched)
    result = dict(date='2026-11-27', scope='Active Elements only',
        inputs_sha256=hashes, active_elements=278,
        all_elements_language_outcomes={g:dict(Counter(r['jesuit_affiliation'] for r in inventory if r['language_group']==g)) for g in ['Latin','Vernacular','Excluded language combination']},
        eligible=sum(r['eligible'] for r in inventory), matched_items=len(matched),
        matched_strata=len(strata), informative_strata=sum(r['informative'] for r in strata),
        informative_items=sum(r['informative_stratum'] for r in matched),
        matched_counts={g: dict(Counter(r['jesuit_affiliation'] for r in matched if r['language_group']==g)) for g in ['Latin','Vernacular']},
        observed_latin_positives=observed, null_distribution={str(x):float(Fraction(w,total)) for x,w in sorted(weights.items())},
        alternative='Higher odds of explicit Jesuit marking in Latin within exact year-place strata',
        exact_one_sided_p=float(upper), exact_one_sided_fraction=str(upper),
        exact_two_sided_probability_ordering_p=float(two),
        conditional_common_odds_ratio_mle=estimate, conditional_equal_tail_95_ci=[low,high],
        mantel_haenszel_odds_ratio=mh_num/mh_den,
        method='Exact fixed-margin stratified conditional test; common odds ratio model; no asymptotic chi-square',
        verification='Integer convolution independently checked by direct enumeration')
    assert len(matched)==18 and len(strata)==8 and result['informative_strata']==3
    assert upper == Fraction(7,12) and two == 1
    write('item_inventory.csv', inventory)
    write('matched_items.csv', matched)
    write('matched_strata.csv', strata)
    (OUT/'statistics.json').write_text(json.dumps(result, indent=2)+'\n')
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
