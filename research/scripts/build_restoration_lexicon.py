#!/usr/bin/env python3
"""Research lexical inventory of existing restoration readings; no new coding."""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'research/results/restoration-lexicon'
INPUTS = ['dataset/data/items.csv','dataset/data/annotations.csv',
          'dataset/data/title_pages.csv','dataset/data/classification_scheme.csv',
          'dataset/scripts/inputs/semantic_review.json',
          'dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json']
TERMS = [('Latin','restituere','Paris_1566',r'\brestituta\b'),
         ('Latin','restituere','London_1620',r'\brestituti\b'),
         ('Latin','restituere','Pisa_1658',r'\brestitutus\b'),
         ('French','restituer','Paris_1609',r'restitués à leur ancienne breueté'),
         ('French','restituer','Paris_1613',r'RESTITVEZ A LEVR\s+ancienne breueté'),
         ('Italian','reassettare','Venice_1543',r'REASSETTATO'),
         ('Italian','rassettare','Venice_1565',r'RASSETTATO'),
         ('Italian','ridurre','Venice_1543',r'ALLA INTEGRITA RIDOTTO'),
         ('Italian','restituire','Rome_1680',r'RESTITVTO'),
         ('Italian','ristaurare','Rome_1680',r'Ristaurati')]


def read(path):
    return list(csv.DictReader((ROOT/path).open()))


def write(name, rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS}
    items={r['item_id']:r for r in read(INPUTS[0])}
    ann={(r['item_id'],r['category_id']):r for r in read(INPUTS[1])}
    ids={k for k in items if items[k]['bibliographic_category']=='Elements' and ann.get((k,'in_comparison_1482_1705'),{}).get('value')=='yes'}
    held=set(json.loads((ROOT/INPUTS[5]).read_text())['item_ids'])
    assert len(ids)==278 and not ids&held
    pages={r['item_id']:r for r in read(INPUTS[2])}
    review=json.loads((ROOT/INPUTS[4]).read_text())['items']
    texts={}
    inventory=[]
    for k in sorted(ids):
        if ann.get((k,'tp_restoration_claim'),{}).get('value')!='yes':
            continue
        path='dataset/'+pages[k]['transcription_path']
        text=(ROOT/path).read_text();texts[k]=text
        hashes[path]=hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
        d=review[k]['decisions']['restoration_claim']
        inventory.append(dict(item_id=k,year=items[k]['year_start'],metadata_languages=items[k]['languages'],
            existing_value=d['value'],existing_evidence=d.get('evidence',{}).get('wording',''),
            existing_rationale=d.get('rationale',''),transcription=text,
            source_reference=ann[k,'tp_restoration_claim']['source_reference']))
    assert len(inventory)==22
    write('existing_positive_readings.csv',inventory)
    terms=[]
    for language,lemma,k,pattern in TERMS:
        m=re.search(pattern,texts[k],re.I)
        assert m, (k,pattern)
        terms.append(dict(wording_language=language,lemma=lemma,item_id=k,
            exact_wording=m.group(),start_offset=m.start(),end_offset=m.end(),
            existing_category='tp_restoration_claim',existing_value='yes',
            evidence_scope='Illustrative attested form, not a newly assigned release category'))
    write('attested_verbs.csv',terms)
    selected={'other_educational_authorities','claim_ancient_authority_restoration',
              'tp_restoration_claim','philological_restoration','euclid_use_authority'}
    schema=[r for r in read(INPUTS[3]) if r['category_id'] in selected]
    (OUT/'schema_reference.json').write_text(json.dumps(schema,indent=2,ensure_ascii=False)+'\n')
    (OUT/'euclid_1545_caiani.bib').write_text('''@book{Euclid1545Caiani,
  author    = {Euclid},
  title     = {I quindici libri degli elementi di Euclide, di greco tradotti in lingua thoscana},
  year      = {1545},
  address   = {Roma},
  publisher = {Antonio Blado},
  language  = {Italian},
  note      = {Translated by Angelo Caiani. EDIT16: CNCE 18355; SBN: RMSE006284}
}
''')
    (OUT/'provenance.json').write_text(json.dumps(dict(inputs_sha256=hashes,
        scope='278 active metadata-defined Elements; existing 22 restoration positives',
        lexical_labels='Linguistic descriptions of printed wording, not bibliographic-language corrections',
        bibliography_source='University of Pisa SBN catalogue RMSE006284: author Euclides; translator Angelo Caiani at A2r; Antonio Blado, Rome 1545; Italian; EDIT16 CNCE 18355',
        new_release_categories=False,new_transcriptions=False),indent=2)+'\n')
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    print('Exported 22 existing readings, 10 illustrative verb forms, schema references and Caiani BibTeX.')


if __name__=='__main__':
    main()
