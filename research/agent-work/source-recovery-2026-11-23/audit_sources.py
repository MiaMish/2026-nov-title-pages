#!/usr/bin/env python3
"""Audit the current release and preserve checksum-matched local witnesses.

Images stay in the Git-ignored agent archive, outside the release dataset.
Pass --image-index only for an initial recovery from additional local locations.
Without it, recheck the preserved images and the distributed dataset images.
"""
import argparse
import collections
import csv
import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATASET = ROOT / 'dataset'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image-index', type=Path)
    args = parser.parse_args()
    index = collections.defaultdict(list)
    if args.image_index:
        for sha, paths in json.loads(args.image_index.read_text()).items():
            index[sha].extend(Path(p) for p in paths)
    for folder in [HERE / 'images', DATASET / 'sources/images']:
        for path in folder.glob('*'):
            if path.is_file():
                index[digest(path)].insert(0, path)
    inputs = DATASET / 'scripts/inputs'
    semantic = json.loads((inputs / 'semantic_review.json').read_text())['items']
    comparisons = json.loads((inputs / 'source_comparison.json').read_text())['items']
    evidence = json.loads((inputs / 'source_evidence.json').read_text())['items']
    rows = []
    for tp in csv.DictReader((DATASET / 'data/title_pages.csv').open()):
        key = tp['item_id']
        witness = semantic.get(key, {}).get('witness', {})
        expected = (witness.get('image_sha256')
                    or evidence.get(key, {}).get('image_sha256')
                    or comparisons.get(key, {}).get('image_sha256', ''))
        text_path = DATASET / tp['transcription_path'] if tp['transcription_path'] else None
        text_hash = digest(text_path) if text_path and text_path.is_file() else ''
        reviewed_hash = semantic.get(key, {}).get('transcription_sha256', '')
        if reviewed_hash and text_hash != reviewed_hash:
            raise ValueError('Reviewed transcription missing or changed: ' + key)
        image_path = ''
        if expected:
            for source in index.get(expected, []):
                if not source.is_file() or digest(source) != expected:
                    continue
                destination = HERE / 'images' / (key + source.suffix.lower())
                destination.parent.mkdir(exist_ok=True)
                if destination.exists() and digest(destination) != expected:
                    raise ValueError('Refusing to overwrite different image: ' + str(destination))
                if not destination.exists():
                    shutil.copy2(source, destination)
                assert digest(destination) == expected
                image_path = destination.relative_to(ROOT).as_posix()
                break
        rows.append({
            'item_id': key,
            'title_page_status': tp['title_page_status'],
            'source_comparison_status': tp['source_comparison_status'],
            'transcription_path': tp['transcription_path'],
            'transcription_status': ('present' if text_hash else 'missing_file') if text_path else 'no_released_transcription',
            'transcription_sha256': text_hash,
            'reviewed_text_hash_verified': 'yes' if reviewed_hash else 'not_semantically_reviewed',
            'expected_image_sha256': expected,
            'preserved_image_path': image_path,
            'image_status': (('preserved_exact_witness' if key in semantic else 'archived_excluded_image') if image_path else 'missing_recorded_witness') if expected else ('author_verified_text_only' if witness.get('image_inspected') is False else 'no_selected_witness_hash'),
            'source_url': tp['source_url'],
            'notes': tp['notes'],
        })
    with (HERE / 'inventory.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        'scope': 'Current frozen release: 822 items; distinct from historical 909-title-page report population.',
        'items': len(rows),
        'transcriptions': dict(collections.Counter(r['transcription_status'] for r in rows)),
        'images': dict(collections.Counter(r['image_status'] for r in rows)),
        'semantic_reviewed_text_hashes_verified': sum(r['reviewed_text_hash_verified'] == 'yes' for r in rows),
        'distributed_images': sum(bool(r['image_path']) for r in csv.DictReader((DATASET / 'data/title_pages.csv').open())),
        'image_storage': 'Local-only Git-ignored images/ beside this report. No additional images added to the release or cleared for redistribution.',
        'missing_transcription_item_ids': [r['item_id'] for r in rows if r['transcription_status'] != 'present'],
        'missing_recorded_image_item_ids': [r['item_id'] for r in rows if r['image_status'] == 'missing_recorded_witness'],
    }
    (HERE / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if any(r['transcription_status'] == 'missing_file' or r['image_status'] == 'missing_recorded_witness' for r in rows):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
