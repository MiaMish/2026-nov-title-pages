#!/usr/bin/env python3
"""Prepare authored evidence and negative-screen records for release review."""
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT/'research/data/ancient-authority'
OUT = ROOT/'research/results/ancient-authority'
CID = 'tp_ancient_scholar_authority'
INPUTS = ['data/items.csv','data/annotations.csv','data/title_pages.csv',
          'scripts/inputs/semantic_review.json','scripts/inputs/euclid_use_review_2026-11-23.json',
          'scripts/inputs/temporary_corpus_hold_2026-11-23.json']
# Broad candidate retrieval only; these patterns do not make positive decisions.
CUES = r'e[uv]clid|ευκλει|εὐκλει|archim|apollon|ptole|theon|θεων|θέων|προκλ|αρχιμ|procl|papp|marin[io]|bo[eë]t|arist|plato|πλάτ|πλατ|pyth|πυθα|hypsi|ipsicl|hippo|eutoc|hero[nm]|heronis|ηρων|ἥρων|nicoma|vitru|galen|cleom|cleon|dioph|isaac|psell|porphyr|porfir|theodos|eudox|socr|sami|ancien|antiqu|antich|antig|veter|prisc|old |graec|grec|greek|griech|griek|byzant|themist|euseb|niceph|time[oua]|theophr|zenon|iamblich|homer|hesiod|cicer|senec|horat|hygin|macrob|nicand|aelian|veget|frontin|quintil|plin|lucre|isidor|martian|cassiod|nicet|suidas|dioscor|avicen|averro|alenus|aleni|hiero[cg]|hypat|plutarch|philol|columell|authorit|auctorit|autorité|auteurs|authors|autori|secundum|secondo|selon|nach.{0,35}(lehr|weis|regel)'


def read(p):
    return list(csv.DictReader((ROOT/'dataset'/p).open()))


def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    items={r['item_id']:r for r in read(INPUTS[0])}
    ann={(r['item_id'],r['category_id']):r['value'] for r in read(INPUTS[1])}
    pages={r['item_id']:r for r in read(INPUTS[2])}
    prior=json.loads((ROOT/'dataset'/INPUTS[3]).read_text())['items']
    euclid=json.loads((ROOT/'dataset'/INPUTS[4]).read_text())['items']
    active={k for k in items if ann.get((k,'in_comparison_1482_1705'))=='yes'}
    held=set(json.loads((ROOT/'dataset'/INPUTS[5]).read_text())['item_ids'])
    assert len(active)==775 and not active&held
    authored=json.loads((BASE/'authored_candidates.json').read_text())
    assert set(authored)<=active
    readings={};inventory=[];nonnegative=[]
    for k in sorted(active):
        page=pages[k];path=page['transcription_path']
        available=k in prior
        text=(ROOT/'dataset'/path).read_text() if path else ''
        assert available == (page['source_comparison_status'] in {'matched','corrected','author_verified_text'})
        norm=''.join(c for c in unicodedata.normalize('NFKD',text.lower().replace('æ','ae').replace('œ','oe')) if not unicodedata.combining(c))
        norm=re.sub(r'-\s*','',norm)
        hits=sorted(set(m.group() for m in re.finditer(CUES,norm,re.I)))
        d=authored.get(k)
        if not available:
            assert not d
            value='unassessed';rationale='No accepted usable own-item title witness in the active corpus; absence of evidence is not a negative finding.'
        elif d:
            value=d['value'];rationale=d['rationale']
        else:
            value='no'
            rationale=('Available own-item title text screened in full and candidate context checked: no qualifying scholarly praise, standard-setting reliance, ancient commentary, relevant attributed warrant or documented named exemplar. Bare author/work names, accompanying-work lists, language labels, ancient subject matter and modern/medieval-western contributors are insufficient.' if hits else 'Full available own-item title text screened for named and collective ancient/Byzantine scholarly appeals; no candidate appeal identified. No ancient identity is inferred from a modern contributor, printer, institution, generic approved authors or unqualified novelty claim.')
        r=dict(value=value,rationale=rationale,scholars=d.get('scholars',[]) if d else [],
            subtype=d.get('subtype','') if d else '',
            assessment_basis='unavailable' if not available else 'semantic_candidate_reading' if hits or d else 'full_text_negative_screen',
            title_text_path=path if available else '',
            transcription_sha256=hashlib.sha256(text.encode()).hexdigest() if available else None,
            prior_witness=prior[k]['witness'] if available else None,
            prior_source_reference='scripts/inputs/semantic_review.json#/items/'+k if available else None,
            new_image_inspection=False,candidate_cues=hits,evidence=[])
        if d and d.get('prior_visual'):
            old=euclid[k]['decisions']['euclid_use_authority']
            assert old['value']=='yes' and euclid[k]['prior_witness']==prior[k]['witness']
            r['evidence'].append(dict(basis='prior_own_item_visual_reading',wording=old['evidence']['wording'],
                locator=old['evidence']['locator'],source_reference=f'scripts/inputs/euclid_use_review_2026-11-23.json#/items/{k}/decisions/euclid_use_authority',
                prior_evidence=old['evidence']))
        elif d:
            m=re.search(d['pattern'],text,re.I|re.S)
            assert m,(k,d['pattern'])
            r['evidence'].append(dict(basis='retained_own_item_title_text',wording=m.group(),
                start_offset=m.start(),end_offset=m.end(),source_reference=path,
                locator='Exact Unicode span in the complete accepted own-item title transcription; no fresh image inspection.'))
        readings[k]=r
        inventory.append(dict(item_id=k,corpus=items[k]['bibliographic_category'],year=items[k]['year_start'],
            value=value,subtype=r['subtype'],scholars='; '.join(r['scholars']),assessment_basis=r['assessment_basis'],
            evidence=' | '.join(e['wording'] for e in r['evidence']),rationale=rationale))
        if d:nonnegative.append(inventory[-1])
    scheme=json.loads((BASE/'scheme.json').read_text())
    review=dict(scheme_version=scheme['version'],date='2026-11-27',category_id=CID,
        scope_item_ids=sorted(active),author_item_review='pending',
        method='Full accepted-text screening for all active items; semantic contextual decisions for retrieved candidates; prior own-item visual warrants reused only with explicit reference. No positive assignment from keyword matches alone, no representative inheritance, no fresh image inspection.',
        candidate_pattern=CUES,
        release_dependency_sha256={p:hashlib.sha256((ROOT/'dataset'/p).read_bytes()).hexdigest() for p in INPUTS if p!='data/annotations.csv'},
        items=readings)
    (BASE/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    write('item_inventory.csv',inventory);write('positive_uncertain_cases.csv',nonnegative)
    summary={scope:dict(Counter(r['value'] for r in inventory if scope=='All active' or r['corpus']==scope)) for scope in ['All active','Elements','other mathematical book']}
    summary['assessment_bases']=dict(Counter(r['assessment_basis'] for r in readings.values()))
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
