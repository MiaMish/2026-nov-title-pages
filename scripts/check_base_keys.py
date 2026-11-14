#!/usr/bin/env python3
"""Verify this repository's frozen title-page corpus and imported snapshots."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data' / 'base_keys'


def key_file(name: str) -> set[str]:
    return {line.strip() for line in (BASE / name).read_text(encoding='utf-8').splitlines() if line.strip()}


def csv_keys(path: Path, column: str) -> set[str]:
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return {row[column].strip() for row in csv.DictReader(handle) if row[column].strip()}


def compare(label: str, expected: set[str], actual: set[str], allow_extra: bool = False) -> list[str]:
    print(f'{label}: frozen={len(expected)} actual={len(actual)}')
    errors = []
    if expected - actual:
        errors.append(f'{label}: missing keys: {sorted(expected - actual)}')
    if actual - expected and allow_extra:
        print(f"{label}: excluding metadata keys outside frozen corpus: {sorted(actual - expected)}")
    elif actual - expected:
        errors.append(f'{label}: unexpected keys: {sorted(actual - expected)}')
    return errors


def main() -> None:
    errors = []
    corpus = ROOT / 'data/analysis_ready/title_page_corpus.csv'
    for label, filename, path, column in [
        ('title pages', 'title_page_keys.txt', corpus, 'title_page_key'),
        ('representatives', 'title_page_representative_keys.txt', corpus, 'classification_key'),
        ('Elements representatives', 'title_page_elements_representative_keys.txt',
         ROOT / 'data/analysis_ready/elements_modes.csv', 'classification_key'),
        ('print geography', 'title_page_elements_print_geography_keys.txt',
         ROOT / 'data/metadata/metadata_elements_print.csv', 'key'),
    ]:
        errors += compare(label, key_file(filename), csv_keys(path, column), allow_extra=label == "print geography")
    for line in (BASE / 'metadata_checksums.sha256').read_text(encoding='utf-8').splitlines():
        expected, relative = line.split('  ', 1)
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f'metadata snapshot changed: {relative}')
    for record in json.loads((ROOT / 'data/imported_sources.json').read_text(encoding='utf-8'))['sources']:
        path = ROOT / record['local_path']
        if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
            errors.append(f'imported source changed: {record["local_path"]}')
    sources = ROOT / 'writing/sources'
    for line in (sources / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected, relative = line.split('  ', 1)
        if hashlib.sha256((sources / relative).read_bytes()).hexdigest() != expected:
            errors.append(f'writing source changed: {relative}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Frozen corpus, imported metadata/classification snapshots, and writing sources verified.')


if __name__ == '__main__':
    main()
