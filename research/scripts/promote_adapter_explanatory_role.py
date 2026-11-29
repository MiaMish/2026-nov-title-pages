#!/usr/bin/env python3
"""Stage and validate the explicitly requested feature; --apply promotes reviewed bytes."""
import argparse
import csv
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / 'dataset'
BASE = ROOT / 'research/data/explanatory-role'
STAGE = Path('/tmp/euclid-adapter-explanatory-role-stage/dataset')
REPORT = ROOT / 'research/results/explanatory-role/promotion_validation.json'
CID = 'tp_adapter_explanatory_role'
PARAGRAPH = ('The author-requested tp_adapter_explanatory_role extension assesses only the 278 active metadata-defined Elements items, counting retained reprints separately and excluding temporary holds. Full semantic readings of all 272 available accepted own-item transcriptions give 78 yes, 184 no and 10 uncertain; six absent/unusable witnesses remain unassessed. Presence is 78/262 = 29.8% of definite decisions, 78/272 = 28.7% of assessed transcriptions and 78/278 = 28.1% of all active Elements items. The category records explanation, exposition, commentary, scholia, explanatory notes/examples, a targeted explanatory aid or dialogic exposition expressly associated with an early modern adapter’s presentation. It includes explicitly credited early modern source adapters while distinguishing them from later translators/abridgers; it does not assert originality. Translation, proof, generic ease, visual illustration and ancient/medieval commentary alone are insufficient. Positive explanation targets are Elements 69, other Euclidean works four, accompanying mathematical material two and other selected material three. These are targets on selected leaves within the fixed Elements population, not new corpus classifications. Ten uncertainties concern attribution or interpretation versus translation. This is not a frequency count of explain verbs. Definitions, exact request, full-transcription readings, credited contributors, expression types, targets, rationales, literal spans/Unicode offsets, transcription hashes and prior witnesses are bundled in scripts/inputs/adapter_explanatory_role_scheme_2026-11-29.json and adapter_explanatory_role_review_2026-11-29.json. No new images, sources, transcriptions, metadata or prior classifications; no assignments to other-mathematical or held items. The original 23-category core remains unchanged. Agent item interpretations and manuscript use await author review.')


def snapshot(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise ValueError('Ambiguous patch anchor: ' + str(path) + ' ' + old[:80])
    path.write_text(text.replace(old, new))


def corruption_checks():
    spec = importlib.util.spec_from_file_location('role_check', BASE / 'release_module.py')
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    scheme = json.loads((BASE / 'scheme.json').read_text())
    original = json.loads((BASE / 'review.json').read_text())
    data = {n: list(csv.DictReader((DATASET / 'data' / (n+'.csv')).open(newline=''))) for n in ['items','title_pages','annotations']}
    positive = next(k for k,e in original['items'].items() if e['value']=='yes')
    missing = next(k for k,e in original['items'].items() if e['value']=='unassessed')
    mutations = {
        'missing active reading': lambda r: r['items'].pop(positive),
        'altered evidence offsets': lambda r: r['items'][positive]['evidence'][0].update(start_offset=0),
        'missing credited contributor': lambda r: r['items'][positive].update(credited_explanatory_contributor=''),
        'altered transcription hash': lambda r: r['items'][positive].update(transcription_sha256='0'*64),
        'missing witness treated as negative': lambda r: r['items'][missing].update(value='no'),
        'invented new image inspection': lambda r: r['items'][positive].update(new_image_inspection=True),
        'outside scope item': lambda r: r['items'].update({'outside_scope': r['items'][positive]})}
    # Ensure a real change when the first selected evidence already starts at zero.
    mutations['altered evidence offsets'] = lambda r: r['items'][positive]['evidence'][0].update(start_offset=r['items'][positive]['evidence'][0]['start_offset']+1)
    rejected = []
    for name, mutate in mutations.items():
        r = json.loads(json.dumps(original)); mutate(r)
        try: mod.validate_readings(DATASET, data, scheme, r)
        except (ValueError, KeyError): rejected.append(name)
        else: raise ValueError('Corruption not rejected: ' + name)
    return rejected


def stage():
    before = snapshot(DATASET)
    if STAGE.parent.exists(): shutil.rmtree(STAGE.parent)
    shutil.copytree(DATASET, STAGE, ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy2(BASE / 'release_module.py', STAGE / 'scripts/adapter_explanatory_role.py')
    for source, name in [('scheme.json','adapter_explanatory_role_scheme_2026-11-29.json'),('review.json','adapter_explanatory_role_review_2026-11-29.json')]:
        shutil.copy2(BASE / source, STAGE / 'scripts/inputs' / name)
    build = STAGE / 'scripts/build_dataset.py'
    replace(build, 'from ancient_authority import add_scheme as add_ancient_authority_scheme, add_readings as add_ancient_authority_readings',
        'from ancient_authority import add_scheme as add_ancient_authority_scheme, add_readings as add_ancient_authority_readings\nfrom adapter_explanatory_role import add_scheme as add_explanatory_role_scheme, add_readings as add_explanatory_role_readings')
    replace(build, '    add_ancient_authority_scheme(ROOT, category)', '    add_explanatory_role_scheme(ROOT, category)\n    add_ancient_authority_scheme(ROOT, category)')
    replace(build, '    add_ancient_authority_readings(ROOT, tables, annotation, ident, reviewed_evidence)',
        '    add_explanatory_role_readings(ROOT, tables, annotation, ident, reviewed_evidence)\n    add_ancient_authority_readings(ROOT, tables, annotation, ident, reviewed_evidence)')
    replace(build, '                "## Scoped Elements book-coverage feature", "",',
        '                "## Adapter explanatory role", "",\n                '+repr(PARAGRAPH)+', "",\n                "## Scoped Elements book-coverage feature", "",')
    provenance = STAGE / 'scripts/annotation_provenance.py'
    replace(provenance, "elif cid in {'tp_book_coverage_explicit',", "elif cid in {'tp_adapter_explanatory_role', 'tp_book_coverage_explicit',")
    replace(provenance, "        elif cid.startswith('tp_'):\n            group = 'core'",
        "        elif cid == 'tp_adapter_explanatory_role':\n            group = 'adapter_explanatory_role'\n        elif cid.startswith('tp_'):\n            group = 'core'")
    metadata = STAGE / 'scripts/inputs/annotation_provenance_2026-11-23.json'
    p = json.loads(metadata.read_text())
    p['groups']['adapter_explanatory_role'] = dict(
        annotated_by='Codex agent; author requested category, full-transcription assessment and schema inclusion; item-level author review pending',
        annotation_when='2026-11-29', annotation_model='not recorded in accessible execution metadata',
        annotation_reasoning_effort='not recorded in accessible execution metadata', annotation_prompt_status='recovered_task_request',
        annotation_prompt_reference='scripts/inputs/adapter_explanatory_role_scheme_2026-11-29.json#/author_request',
        sources=['scripts/inputs/adapter_explanatory_role_scheme_2026-11-29.json','scripts/inputs/adapter_explanatory_role_review_2026-11-29.json'],
        notes='All 272 accepted own-item full transcriptions read, not just verbs; 278 active Elements scope. Agent semantic interpretations, not independent human double coding. No image inspection or prior-decision inheritance.')
    metadata.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
    validate = STAGE / 'scripts/validate_dataset.py'
    replace(validate, 'from ancient_authority import CID as ANCIENT_AUTHORITY_CID, validate as validate_ancient_authority',
        'from ancient_authority import CID as ANCIENT_AUTHORITY_CID, validate as validate_ancient_authority\nfrom adapter_explanatory_role import CID as EXPLANATORY_ROLE_CID, validate as validate_explanatory_role')
    replace(validate, '        if cid == ANCIENT_AUTHORITY_CID:',
        '        if cid == EXPLANATORY_ROLE_CID:\n            require(annotation["value"] in {"yes", "uncertain"}, "Invalid explanatory-role evidence value")\n            require(segment["category_id"] == "reviewed_wording" and segment["source_reference"] == annotation["source_reference"], "Explanatory-role evidence reference differs")\n            require(annotation["review_status"] == segment["review_status"] == "reviewed", "Explanatory-role evidence lacks agent review status")\n            continue\n        if cid == ANCIENT_AUTHORITY_CID:')
    replace(validate, 'a["category_id"] not in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID}',
        'a["category_id"] not in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID, EXPLANATORY_ROLE_CID}')
    replace(validate, 'r["category_id"] in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID, "has_clavius_reference", "has_commandino_reference"}',
        'r["category_id"] in {BOOK_COVERAGE_CID, CLAVIUS_CID, ANCIENT_AUTHORITY_CID, EXPLANATORY_ROLE_CID, "has_clavius_reference", "has_commandino_reference"}')
    replace(validate, '    validate_ancient_authority(ROOT, data)', '    validate_ancient_authority(ROOT, data)\n    validate_explanatory_role(ROOT, data)')
    readme = STAGE / 'README.md'; readme.write_text(readme.read_text()+'\n## Adapter explanatory role\n\n'+PARAGRAPH+'\n')
    replace(STAGE / 'CHANGELOG.md', '# Changelog\n', '# Changelog\n\n## 2026-11-29 — explanatory role of the adapter\n\n'+PARAGRAPH+'\n')
    outputs = []
    for script in ['build_dataset.py','validate_dataset.py','check_standalone.py']:
        result = subprocess.run([sys.executable, 'scripts/'+script],cwd=STAGE,text=True,capture_output=True)
        outputs.append(dict(script=script,returncode=result.returncode,stdout=result.stdout,stderr=result.stderr))
        if result.returncode:
            print(result.stdout[-4000:]);print(result.stderr[-4000:]);raise RuntimeError('Staged '+script+' failed')
    differences = {}
    for path in sorted((DATASET/'data').glob('*.csv')):
        old = list(csv.DictReader(path.open(newline=''))); new = list(csv.DictReader((STAGE/'data'/path.name).open(newline='')))
        serial = lambda r: json.dumps(r,sort_keys=True,ensure_ascii=False)
        oldset,newset = {serial(r) for r in old},{serial(r) for r in new}
        added,removed = newset-oldset,oldset-newset
        if removed: raise ValueError('Prior rows changed: '+path.name)
        if added:
            if path.name=='annotations.csv':
                assert len(added)==278 and all(json.loads(r)['category_id']==CID for r in added)
            elif path.name=='classification_scheme.csv': assert len(added)==1 and json.loads(next(iter(added)))['category_id']==CID
            elif path.name not in {'segments.csv','annotation_evidence.csv'}: raise ValueError('Unexpected table change: '+path.name)
        differences[path.name]=dict(before=len(old),after=len(new),added=len(added),removed=len(removed))
    after = snapshot(STAGE)
    changed = sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k))
    if any(k.startswith('sources/') for k in changed): raise ValueError('Source material changed')
    if snapshot(DATASET)!=before: raise ValueError('Release changed during staging')
    report = dict(stage=str(STAGE),release_before_sha256=before,staged_sha256=after,changed_files=changed,csv_diff=differences,
        validation=outputs,rejected_corruptions=corruption_checks(),existing_rows_preserved=True,standalone_byte_identical=True,applied=False)
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(validated=True,csv_diff={k:v for k,v in differences.items() if v['added']},rejected_corruptions=report['rejected_corruptions']),indent=2))


def apply():
    report = json.loads(REPORT.read_text())
    if snapshot(DATASET)!=report['release_before_sha256'] or snapshot(STAGE)!=report['staged_sha256']:
        raise ValueError('Release or staged files changed; restage before promotion')
    for rel in report['changed_files']:
        source,dest = STAGE/rel,DATASET/rel
        if not source.exists(): raise ValueError('Unexpected release deletion')
        dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(source,dest)
    if snapshot(DATASET)!=report['staged_sha256']: raise ValueError('Promoted bytes differ')
    report['applied']=True; REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print('Promoted the author-requested validated explanatory-role extension; all prior CSV rows preserved.')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    apply() if args.apply else stage()
