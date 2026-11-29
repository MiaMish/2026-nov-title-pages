#!/usr/bin/env python3
"""Research-only strict Greek-source claims, from existing title readings."""
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'research/results/greek-translation-claims'
INPUTS = ['dataset/data/items.csv','dataset/data/annotations.csv',
          'dataset/data/title_pages.csv','dataset/data/classification_scheme.csv',
          'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
STRICT_ELEMENTS = {'Ansbach_1610','Basel_1562','Lyon_1645','Lyon_1646',
                   'Oxford_1705','Paris_1622','Paris_1632a','Rome_1545a'}
STRICT_OTHER = {'Le_Mans_1663':'Optics','Leiden_1599':'Optics/Catoptrics',
                'Paris_1604':'Optics/Catoptrics','Rome_1591':'Phaenomena','Rome_1609':'Phaenomena'}
CONTEXTUAL = {'Paris_1536','Paris_1544','Paris_1551','Venice_1505','Venice_1510',
              'Paris_1557a','Paris_1557b','Paris_1625','Strasbourg_1557'}


def read(p):
    return list(csv.DictReader((ROOT/p).open()))


def write(name, rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}
    ann={(r['item_id'],r['category_id']):r['value'] for r in read(INPUTS[1])}
    items={r['item_id']:r for r in read(INPUTS[0])}
    ids={k for k in items if items[k]['bibliographic_category']=='Elements' and ann.get((k,'in_comparison_1482_1705'))=='yes'}
    held=set(json.loads((ROOT/INPUTS[5]).read_text())['item_ids'])
    assert len(ids)==278 and not ids & held
    review=json.loads((ROOT/INPUTS[4]).read_text())['items']
    claims,screen=[],[]
    for page in read(INPUTS[2]):
        k=page['item_id']
        if k not in ids or not page['transcription_path']:
            continue
        path='dataset/'+page['transcription_path']
        text=(ROOT/path).read_text()
        hashes[path]=hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
        normalized=text.lower().replace('æ','ae').replace('œ','oe').replace('ſ','s')
        normalized=''.join(c for c in unicodedata.normalize('NFKD',normalized) if not unicodedata.combining(c))
        normalized=re.sub(r'-\s*','',normalized)
        value=ann.get((k,'tp_translation'),'unassessed')
        if k in STRICT_ELEMENTS or k in STRICT_OTHER:
            d=review[k]['decisions']['translation']
            assert value==d['value']=='yes'
            phrase=d['evidence']['wording']
            assert phrase in text, k
            claims.append(dict(item_id=k,year=items[k]['year_start'],languages=items[k]['languages'],
                metadata_category='Elements', advertised_translation_target='Elements' if k in STRICT_ELEMENTS else STRICT_OTHER[k],
                tp_translation=value, exact_wording=phrase, source_reference=f'scripts/inputs/semantic_review.json#/items/{k}/decisions/translation',
                transcription_path=page['transcription_path']))
        if re.search(r'\b(graec\w*|grec\w*|greek|griech\w*|griek\w*)',normalized):
            outcome='strict Elements Greek-source claim' if k in STRICT_ELEMENTS else 'strict Greek-source claim for another Euclidean work' if k in STRICT_OTHER else 'contextual Greek/translation wording; excluded from strict count' if k in CONTEXTUAL else 'no explicit Greek-source translation claim'
            screen.append(dict(item_id=k,tp_translation=value,screening_result=outcome,transcription=text))
    assert len(claims)==13 and sum(r['advertised_translation_target']=='Elements' for r in claims)==8
    assert STRICT_ELEMENTS|set(STRICT_OTHER) <= {r['item_id'] for r in screen}
    write('explicit_claims.csv',claims)
    write('screened_greek_wording.csv',screen)
    counts=Counter(ann.get((k,'tp_translation'),'unassessed') for k in ids)
    assert counts=={'yes':106,'no':162,'uncertain':4,'unassessed':6}
    (OUT/'provenance.json').write_text(json.dumps(dict(date='2026-11-27',inputs_sha256=hashes,
        active_metadata_elements=278,translation_decisions=dict(counts),
        strict_elements_translation_from_greek=8,strict_other_euclidean_works=5,
        strict_metadata_subset_total=13,greek_wording_candidates=len(screen),
        schema_basis='tp_translation=yes plus existing item-specific evidence wording; source language has no separate category',
        release_memberships_changed=False),indent=2)+'\n')
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    print('Strict Elements claims: 8; other Euclidean works in retained metadata subset: 5; Greek-wording candidates:',len(screen))


if __name__=='__main__':
    main()
