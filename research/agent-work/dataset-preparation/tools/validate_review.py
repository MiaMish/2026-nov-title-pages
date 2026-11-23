#!/usr/bin/env python3
"""Check review evidence and scope without applying provisional classifications."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4] / 'dataset'
ARCHIVE = Path(__file__).resolve().parents[1] / 'review-archive'

def evidence_path(value):
    return ARCHIVE / value.removeprefix('review/') if value.startswith('review/') else ROOT / value


def read_json(path):
    return json.loads(evidence_path(path).read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    comparison = read_json('scripts/inputs/source_comparison.json')['items']
    completion = read_json('scripts/inputs/research_assistant_completion_2026-11-22.json')
    require(len(completion['items']) == 23, 'Assistant completion inventory differs')
    for key, finding in completion['items'].items():
        if 'development_image' in finding:
            path = evidence_path(finding['development_image'])
            require(hashlib.sha256(path.read_bytes()).hexdigest() == finding['image_sha256'], 'Assistant attachment changed: ' + key)
            require(comparison[key]['image_sha256'] == finding['image_sha256'], 'Selected leaf differs from supplied attachment: ' + key)
    for sn, record in completion['catalogue_records'].items():
        path = ARCHIVE / 'research_assistant_2026-11-22' / ('ustc-' + sn + '.html')
        require(hashlib.sha256(path.read_bytes()).hexdigest() == record['response_sha256'], 'Retained catalogue response changed: ' + sn)
        require(record['edition']['sn'] == sn, 'Catalogue identity differs from requested record')
    searches = read_json('scripts/inputs/source_search.json')['items']
    require(len(searches) == 60, 'Initial search scope differs from 60 records')
    for key, search in searches.items():
        require(search['initial_status'] == 'no_local_image', 'Search outside assigned scope')
        require(search['attempts'] and all(a.get('result') for a in search['attempts']), 'Search outcome missing: ' + key)
        if search['final_status'] == 'unverified':
            require(comparison[key]['status'] in {'no_local_image','author_verified_text'}, 'Historical unavailable-image search lacks a compatible later source outcome')
            if comparison[key]['status']=='author_verified_text':
                require(comparison[key]['text_verification']['basis']=='author_verified_eip_text', 'Later text verification lacks author provenance')
        else:
            require(search['final_status'] == comparison[key]['status'], 'Search/comparison status differs')
            require(search['witness'] == comparison[key]['witness'], 'Search/comparison witness differs')
    scheme = read_json('review/classification_scheme_proposed.json')
    categories = {c['category_id']: c for c in scheme['categories']}
    pilot = read_json('review/classification_pilot.json')
    require(15 <= len(pilot['items']) <= 20, 'Pilot must contain 15–20 items')
    require(len({r['item_id'] for r in pilot['items']}) == len(pilot['items']), 'Duplicate pilot item')
    with (ROOT / 'data/title_pages.csv').open(newline='') as handle:
        pages = {r['item_id']: r for r in csv.DictReader(handle)}
    with (ROOT / 'data/annotations.csv').open(newline='') as handle:
        require(not any(r['method'] == 'pilot-1' for r in csv.DictReader(handle)), 'Pilot leaked into corpus assignments')
    counts = Counter()
    for item in pilot['items']:
        key = item['item_id']
        require(comparison[key]['status'] in {'matched', 'corrected'}, 'Pilot lacks matching title evidence: ' + key)
        page = pages[key]
        text_path = ROOT / page['transcription_path']
        require(item['transcription_sha256'] == hashlib.sha256(text_path.read_bytes()).hexdigest(), 'Pilot text changed: ' + key)
        witness = item['witness']
        if witness.get('local_image'):
            require(witness['image_sha256'] == hashlib.sha256((evidence_path(witness['local_image'])).read_bytes()).hexdigest(), 'Pilot image changed')
        else:
            require(witness == comparison[key]['witness'], 'Pilot remote witness differs')
        require(set(item['decisions']) == set(categories), 'Missing explicit unassessed category decisions')
        text = text_path.read_text()
        for cid, decision in item['decisions'].items():
            value = decision['value']
            require(value in categories[cid]['allowed_values'], 'Invalid pilot value')
            require(decision['rationale'], 'Missing pilot rationale')
            counts[value] += 1
            evidence = decision.get('evidence', {})
            if value not in {'unassessed', 'no', 'none'}:
                require(bool(evidence.get('wording')), 'Positive/uncertain reading lacks wording')
            if 'start_offset' in evidence:
                require(text[evidence['start_offset']:evidence['end_offset']] == evidence['wording'], 'Pilot offsets changed')
            if value == 'no':
                require(bool(evidence.get('locator')), 'Negative lacks whole-leaf review scope')
    print('Validated bounded searches for 60 initial records, exact witness references, and ' + str(len(pilot['items'])) + ' pilot items: ' + json.dumps(dict(counts), sort_keys=True))


if __name__ == '__main__':
    main()
