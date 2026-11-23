#!/usr/bin/env python3
"""Read-only release drift check, optionally validating a temporary dataset copy."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

RESEARCH = Path(__file__).resolve().parents[1]
DATASET = RESEARCH.parent / 'dataset'
BASELINE = RESEARCH / 'release-control/dataset-baseline.json'


def snapshot(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*'))
            if p.is_file() and '__pycache__' not in p.relative_to(root).parts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--validate', action='store_true',
                        help='Run standalone validation in a temporary copy, without changing the release')
    args = parser.parse_args()
    expected = json.loads(BASELINE.read_text())['files']
    actual = snapshot(DATASET)
    changes = [(kind, name) for kind, names in [
        ('added', actual.keys() - expected.keys()),
        ('removed', expected.keys() - actual.keys()),
        ('modified', {k for k in expected.keys() & actual.keys() if expected[k] != actual[k]})
    ] for name in sorted(names)]
    if changes:
        for kind, name in changes:
            print(f'{kind}: dataset/{name}')
        raise SystemExit('Release differs from baseline. Review dataset and manuscript effects; record changes in research/release-control/CHANGES.md.')
    print(f'Release matches baseline: {len(actual)} files.', flush=True)
    if args.validate:
        with tempfile.TemporaryDirectory(prefix='euclid-release-check-') as temporary:
            isolated = Path(temporary) / 'dataset'
            shutil.copytree(DATASET, isolated, ignore=shutil.ignore_patterns('__pycache__'))
            subprocess.run([sys.executable, 'scripts/check_standalone.py'], cwd=isolated, check=True)
        if snapshot(DATASET) != actual:
            raise SystemExit('Release changed during validation.')
        print('Isolated standalone validation passed; original release unchanged.')


if __name__ == '__main__':
    main()
