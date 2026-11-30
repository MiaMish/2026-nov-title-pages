#!/usr/bin/env python3
"""Index existing provenance and rights metadata; never infer or change permissions."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / 'data' / (name + '.csv')).open(newline='') as f: return list(csv.DictReader(f))


def write(name, rows):
    with (ROOT / 'provenance' / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)


def leaves(value, pointer=''):
    if isinstance(value, dict):
        for k, v in value.items(): yield from leaves(v, pointer + '/' + str(k).replace('~', '~0').replace('/', '~1'))
    elif isinstance(value, list):
        for i, v in enumerate(value): yield from leaves(v, pointer + '/' + str(i))
    elif isinstance(value, str): yield pointer, value


def main():
    pages = read('title_pages'); active = {r['item_id'] for r in read('annotations') if r['category_id'] == 'in_comparison_1482_1705' and r['value'] == 'yes'}
    inputs = ROOT / 'scripts/inputs'
    memberships = json.loads((inputs / 'research_inputs.json').read_text())['corpus_memberships']
    rights = []
    for r in pages:
        k = r['item_id']; own = r['transcription_rights_statement'].startswith('New visual transcription')
        eip = 'origin_eip_csv' in memberships.get(k, [])
        group = ('explicit_new_study_transcription' if own else 'author_verified_EiP_text' if r['source_comparison_status'] == 'author_verified_text'
                 else 'EiP_associated_import_exact_origin_not_proven' if eip else 'other_import_exact_origin_not_documented')
        rights.append(dict(item_id=k, active=k in active, origin_group=group, eip_metadata_membership=eip,
            transcription_path=r['transcription_path'], transcription_source=r['transcription_source'],
            transcription_method=r['transcription_method'], transcription_rights_statement=r['transcription_rights_statement'],
            author_review_required=not own and bool(r['transcription_path']),
            source_url=r['source_url'], facsimile_url=r['facsimile_url'],
            note='Verification is not permission. EiP membership alone does not establish that the exact selected text was copied from the catalogue. Unknown is preserved.'))
    write('TRANSCRIPTION_RIGHTS.csv', rights)
    copies = read('title_page_sources')
    bundled = {r['item_id']:r['image_path'] for r in pages if r['image_path']}
    write('FACSIMILE_RIGHTS.csv', [dict(source_id=r['source_id'], item_id=r['item_id'], source_url=r['source_url'], facsimile_url=r['facsimile_url'],
          image_rights_statement=r['image_rights_statement'], image_redistribution_status=r['image_redistribution_status'],
          rights_basis=r['rights_basis'], bundled_selected_image=bundled.get(r['item_id'], ''),
          note='Permission is copy-specific; bundled image association does not transfer permission to this source-copy row.') for r in copies])
    refs = []
    for path in sorted(inputs.rglob('*.json')):
        for pointer, value in leaves(json.loads(path.read_text())):
            # Historical references remain origin labels; no attempt to fetch originals.
            if re.search(r'(?:research/agent-work/|(?:^|[\s"`])review/|/Users/|attachments?/|rollouts?/)', value):
                refs.append(dict(source=path.relative_to(ROOT).as_posix(), json_pointer=pointer,
                    reference=value if len(value) < 1200 else value[:1200] + ' [display truncated; full value retained at source pointer]',
                    availability='historical_context_or_attachment_bytes_not_distributed',
                    resolution='See author_resolution_index.json for six extracted methodological questions and bundled final decisions; otherwise retain origin label, witness URL/hash and explicit limitations.'))
    for path in sorted(inputs.glob('*.json')):
        refs.append(dict(source='provenance/REFERENCES.csv', json_pointer='', reference=path.relative_to(ROOT).as_posix(),
            availability='bundled_frozen_document', resolution='Distributed input; references into annotations are independently resolved by validate_dataset.py.'))
    for r in pages:
        for field in ['source_url', 'facsimile_url']:
            if r[field]: refs.append(dict(source='data/title_pages.csv', json_pointer='item_id=' + r['item_id'] + '/' + field,
                reference=r[field], availability='public_locator_remote_bytes_not_required',
                resolution='Source identity/inspection hashes and leaf references remain in bundled source/semantic records. Availability of remote bytes is not guaranteed.'))
    write('REFERENCES.csv', refs)
    summary = dict(transcription_groups=dict(Counter(r['origin_group'] for r in rights)),
        active_transcription_groups=dict(Counter(r['origin_group'] for r in rights if r['active'])),
        unknown_selected_text_rights=sum(r['transcription_rights_statement'] == 'unknown' for r in pages),
        active_unknown_selected_text_rights=sum(r['transcription_rights_statement'] == 'unknown' and r['item_id'] in active for r in pages),
        source_copy_rights=dict(Counter(r['image_redistribution_status'] for r in copies)),
        bundled_image_files=len(list((ROOT / 'sources/images').iterdir())),
        rights_inference='None. This indexes existing metadata; it neither grants permissions nor changes data.')
    (ROOT / 'provenance/rights_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__': main()
