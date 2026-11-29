#!/usr/bin/env python3
"""Preserve a reading casebook; do not add or change release classifications."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'research/results/jesuit-omission-cases'
INPUTS = ['dataset/data/items.csv', 'dataset/data/annotations.csv',
          'dataset/data/item_persons.csv', 'dataset/data/persons.csv',
          'dataset/data/title_pages.csv', 'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
CASES = [
    ('Lausanne_1683', 'Claude-François Milliet Dechales', 'adapter', 'named adapter, no order specified', 'Amsterdam_1700', ''),
    ('Amsterdam_1662', 'Christopher Clavius', 'source_author', 'named source author, no order specified', 'Rome_1574', ''),
    ('MorisS-10-3', 'Honoré Fabri', 'adapter', 'pseudonymous author, no order specified', 'MorisS-10-1',
     'https://entities.oclc.org/worldcat/entity/E39PBJfRCkF68mMvBvWkhyCqQq.html'),
    ('MorisS-3-4', 'Jacques de Billy', 'adapter', 'anonymous title leaf, neither name nor order specified', 'MorisS-3-2',
     'https://darwin-online.org.uk/converted/pdf/1839_RoySocLibrary_A3238.pdf'),
    ('3WV6N7', 'Jean Du Breuil', 'adapter', 'anonymous title leaf, neither name nor order specified', '3WRC2Y',
     'https://catalogue.bnf.fr/ark:/12148/cb333528559'),
]


def read(p):
    return list(csv.DictReader((ROOT/p).open()))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    items = {r['item_id']:r for r in read(INPUTS[0])}
    ann = {(r['item_id'],r['category_id']):r for r in read(INPUTS[1])}
    people = {r['person_id']:r['preferred_name'] for r in read(INPUTS[3])}
    links = read(INPUTS[2])
    pages = {r['item_id']:r for r in read(INPUTS[4])}
    review = json.loads((ROOT/INPUTS[5]).read_text())['items']
    held = set(json.loads((ROOT/INPUTS[6]).read_text())['item_ids'])
    hashes = {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}
    rows = []
    for k, person, role, kind, contrast, authority in CASES:
        assert k not in held and contrast not in held
        assert ann[k,'in_comparison_1482_1705']['value']=='yes'
        assert ann[k,'tp_jesuit_affiliation']['value']=='no'
        assert ann[contrast,'tp_jesuit_affiliation']['value']=='yes'
        assert any(r['item_id']==k and r['relationship_type']==role and people[r['person_id']]==person for r in links)
        texts = {}
        for key in [k,contrast]:
            path = 'dataset/'+pages[key]['transcription_path']
            hashes[path] = hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
            texts[key] = (ROOT/path).read_text().strip()
        rows.append(dict(item_id=k, year=items[k]['year_start'], languages=items[k]['languages'],
            corpus=items[k]['bibliographic_category'], person=person, recorded_role=role,
            case_type=kind, existing_jesuit_marking='no', existing_rationale=review[k]['decisions']['jesuit_affiliation']['rationale'],
            transcription_path=pages[k]['transcription_path'], transcription=texts[k],
            positive_contrast_item=contrast,
            positive_contrast_wording=review[contrast]['decisions']['jesuit_affiliation'].get('evidence',{}).get('wording',''),
            positive_contrast_transcription=texts[contrast], external_attribution_reference=authority))
    with (OUT/'cases.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (OUT/'provenance.json').write_text(json.dumps(dict(inputs_sha256=hashes,
        scope='Five illustrative active-corpus cases including Lausanne; not an exhaustive census of Jesuit identities',
        new_classifications=False, new_transcriptions=False,
        external_checks='External catalogue/bibliography checks support selected author attributions; no new witness was imported'),indent=2)+'\n')
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    print('Wrote',len(rows),'case records, preserving existing decisions and text.')


if __name__=='__main__':
    main()
