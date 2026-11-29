#!/usr/bin/env python3
"""Stage, validate and explicitly promote the author-requested extension."""
import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DATASET=ROOT/'dataset'
BASE=ROOT/'research/data/ancient-authority'
STAGE=Path('/tmp/euclid-ancient-authority-stage/dataset')
REPORT=ROOT/'research/results/ancient-authority/promotion_validation.json'
CID='tp_ancient_scholar_authority'
PARAGRAPH=('The author-requested tp_ancient_scholar_authority extension covers all 775 active items, including retained reprints and excluding fixed temporary holds. It records explicit praise, standards or demonstrative warrants, advertised reliance on ancient/Byzantine commentary or scholia, relevant attributed mathematical maxims/lineages, and named exemplars. Bare ancient names, work lists and Greek-language labels alone do not qualify. The author confirmed that advertised scholarly reliance counts. There are 80 yes, 673 no, nine uncertain and 13 unassessed decisions (Elements 55/213/4/6; other mathematics 25/460/5/7). Binary denominators are 753 overall, 268 Elements and 485 other mathematics. Full accepted-text screening is recorded separately from contextual candidate readings; 395 candidate cases received semantic contextual assessment and 367 negative findings arise from the comprehensive text screen. Four own-item visual warrants are explicitly reused from prior source records without new image inspection or invented offsets. Exact text evidence, hashes, prior witnesses, scope, exclusions, author request/clarification and per-item bases are bundled in scripts/inputs/ancient_authority_scheme_2026-11-27.json and ancient_authority_review_2026-11-27.json. No existing classification, metadata, membership, transcription or source witness changed. The original 23-category core remains intact; this is a separate extension. Agent interpretations and manuscript use remain for author review.')


def snap(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


def replace(path,old,new):
    text=path.read_text()
    if text.count(old)!=1:raise ValueError('Ambiguous patch anchor: '+str(path)+' '+old[:60])
    path.write_text(text.replace(old,new))


def stage():
    if STAGE.parent.exists():shutil.rmtree(STAGE.parent)
    shutil.copytree(DATASET,STAGE,ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy2(BASE/'release_module.py',STAGE/'scripts/ancient_authority.py')
    for source,target in [('scheme.json','ancient_authority_scheme_2026-11-27.json'),('review.json','ancient_authority_review_2026-11-27.json')]:
        shutil.copy2(BASE/source,STAGE/'scripts/inputs'/target)
    build=STAGE/'scripts/build_dataset.py'
    replace(build,'from credential_tables import write as write_credential_tables',
        'from credential_tables import write as write_credential_tables\nfrom ancient_authority import add_scheme as add_ancient_authority_scheme, add_readings as add_ancient_authority_readings')
    replace(build,'    add_credential_types_scheme(ROOT, category)','    add_ancient_authority_scheme(ROOT, category)\n    add_credential_types_scheme(ROOT, category)')
    replace(build,'    add_credential_types_readings(ROOT, tables, annotation, ident, reviewed_evidence)',
        '    add_ancient_authority_readings(ROOT, tables, annotation, ident, reviewed_evidence)\n    add_credential_types_readings(ROOT, tables, annotation, ident, reviewed_evidence)')
    anchor='                "The separate tp_book_coverage_explicit feature'
    text=build.read_text();assert text.count(anchor)==1
    build.write_text(text.replace(anchor,'                '+repr(PARAGRAPH)+', "",\n'+anchor))
    prov=STAGE/'scripts/annotation_provenance.py'
    replace(prov,"        elif cid.startswith('tp_'):\n            group = 'core'", "        elif cid == 'tp_ancient_scholar_authority':\n            group = 'ancient_authority'\n        elif cid.startswith('tp_'):\n            group = 'core'")
    metadata=STAGE/'scripts/inputs/annotation_provenance_2026-11-23.json'
    p=json.loads(metadata.read_text())
    p['groups']['ancient_authority']=dict(annotated_by='Codex agent; author requested scheme and confirmed scholarly reliance; author item-level review pending',
        annotation_when='2026-11-27',annotation_model='not recorded in accessible execution metadata',
        annotation_reasoning_effort='not recorded in accessible execution metadata',annotation_prompt_status='recovered_task_request',
        annotation_prompt_reference='scripts/inputs/ancient_authority_scheme_2026-11-27.json#/author_request',
        sources=['scripts/inputs/ancient_authority_scheme_2026-11-27.json','scripts/inputs/ancient_authority_review_2026-11-27.json'],
        notes='Full available-text screen with semantic candidate decisions; prior own-item visual warrants expressly referenced, no fresh inspection. Original 23-category readings preserved. Not independent human double coding.')
    metadata.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
    validate=STAGE/'scripts/validate_dataset.py'
    replace(validate,'from credential_tables import validate as validate_credential_tables','from credential_tables import validate as validate_credential_tables\nfrom ancient_authority import CID as ANCIENT_AUTHORITY_CID, validate as validate_ancient_authority')
    replace(validate,'        if cid.startswith(CREDENTIAL_TYPES_PREFIX):',
        '        if cid == ANCIENT_AUTHORITY_CID:\n            require(annotation["value"] in {"yes", "uncertain"}, "Invalid ancient-authority evidence value")\n            require(segment["category_id"] == "reviewed_wording" and segment["source_reference"] == annotation["source_reference"], "Ancient-authority evidence reference differs")\n            require(annotation["review_status"] == segment["review_status"] == "reviewed", "Ancient-authority evidence lacks agent review status")\n            continue\n        if cid.startswith(CREDENTIAL_TYPES_PREFIX):')
    replace(validate,'r["category_id"] in {BOOK_COVERAGE_CID, CLAVIUS_CID, "has_clavius_reference", "has_commandino_reference"}',
        'r["category_id"] in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID, "has_clavius_reference", "has_commandino_reference"}')
    replace(validate,'    validate_credential_tables(ROOT, data)','    validate_credential_tables(ROOT, data)\n    validate_ancient_authority(ROOT, data)')
    replace(validate,'a["category_id"] not in {BOOK_COVERAGE_CID, CLAVIUS_CID}',
        'a["category_id"] not in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID}')
    readme=STAGE/'README.md';readme.write_text(readme.read_text()+'\n## Ancient and Byzantine scholarly authority\n\n'+PARAGRAPH+'\n')
    log=STAGE/'CHANGELOG.md'
    replace(log,'# Changelog\n','# Changelog\n\n## 2026-11-27 — ancient and Byzantine scholarly authority\n\n'+PARAGRAPH+'\n')
    outputs=[]
    for script in ['build_dataset.py','validate_dataset.py','check_standalone.py']:
        r=subprocess.run([sys.executable,'scripts/'+script],cwd=STAGE,text=True,capture_output=True)
        outputs.append(dict(script=script,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr))
        if r.returncode:
            print(r.stdout[-5000:]);print(r.stderr[-5000:]);raise RuntimeError('Staged '+script+' failed')
    # Review every pre-existing row, including source/metadata/classifications.
    differences={}
    for source in sorted((DATASET/'data').glob('*.csv')):
        with source.open() as f:old=list(csv.DictReader(f))
        with (STAGE/'data'/source.name).open() as f:new=list(csv.DictReader(f))
        serial=lambda r:json.dumps(r,sort_keys=True,ensure_ascii=False)
        oldset={serial(r) for r in old};newset={serial(r) for r in new}
        removed=oldset-newset;added=newset-oldset
        if removed:raise ValueError('Existing rows changed/removed: '+source.name)
        if added:
            if source.name=='annotations.csv':
                assert len(added)==775 and all(json.loads(s)['category_id']==CID for s in added)
            elif source.name=='classification_scheme.csv':
                assert len(added)==1 and json.loads(next(iter(added)))['category_id']==CID
            elif source.name not in {'segments.csv','annotation_evidence.csv'}:
                raise ValueError('Unexpected changed table: '+source.name)
        differences[source.name]=dict(before=len(old),after=len(new),added=len(added),removed=len(removed))
    before,after=snap(DATASET),snap(STAGE)
    changed=sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k))
    if any(k.startswith('sources/') for k in changed):raise ValueError('Source media changed')
    report=dict(stage=str(STAGE),release_before_sha256=before,staged_sha256=after,
        changed_files=changed,csv_diff=differences,validation=outputs,
        independent_standalone_byte_identical=True,existing_rows_preserved=True,applied=False)
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(changed_files=changed,csv_diff={k:v for k,v in differences.items() if v['added']},validated=True),indent=2))


def apply():
    report=json.loads(REPORT.read_text())
    if snap(DATASET)!=report['release_before_sha256'] or snap(STAGE)!=report['staged_sha256']:
        raise ValueError('Release or reviewed staged files changed; restage before applying')
    for rel in report['changed_files']:
        source=STAGE/rel;dest=DATASET/rel
        if not source.exists():raise ValueError('Unexpected release deletion')
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,dest)
    assert snap(DATASET)==report['staged_sha256']
    report['applied']=True
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print('Promoted validated author-requested extension; no existing CSV rows changed.')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    apply() if args.apply else stage()
