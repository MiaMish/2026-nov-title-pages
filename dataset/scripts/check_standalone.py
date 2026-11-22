#!/usr/bin/env python3
"""Validate this dataset folder and rebuild an isolated copy without creating a release archive."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(root, script):
    return subprocess.run([sys.executable, 'scripts/' + script], cwd=root,
                          check=True, capture_output=True, text=True).stdout.strip()


def snapshot(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file()
            and '__pycache__' not in p.parts
            and 'validation' not in p.relative_to(root).parts
            and p.name != 'SHA256SUMS'}


def main():
    validation = run(ROOT, 'validate_dataset.py')
    coverage = json.loads(run(ROOT, 'audit_semantic_coverage.py'))
    run(ROOT, 'audit_metadata.py')
    with tempfile.TemporaryDirectory(prefix='euclid-dataset-rebuild-') as temporary:
        isolated = Path(temporary) / 'dataset'
        shutil.copytree(ROOT, isolated, ignore=shutil.ignore_patterns('__pycache__', 'validation', 'SHA256SUMS'))
        before = snapshot(isolated)
        run(isolated, 'build_dataset.py')
        isolated_validation = run(isolated, 'validate_dataset.py')
        after = snapshot(isolated)
        changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
        if changed:
            raise ValueError('Isolated rebuild changed files: ' + ', '.join(changed))
    report = {'scope': 'Current dataset folder only; no manuscript, agent archive, original checkout or network dependency.',
              'version': json.loads((ROOT / 'datapackage.json').read_text())['version'],
              'dataset_validation': validation, 'isolated_validation': isolated_validation,
              'standalone_byte_identical': True, 'compared_files': len(before),
              'coverage': coverage}
    destination = ROOT / 'validation/standalone_rebuild.json'
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    paths = [p for p in sorted(ROOT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name != 'SHA256SUMS']
    (ROOT / 'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(ROOT).as_posix() + '\n' for p in paths))
    print(json.dumps({'standalone_byte_identical': True, 'compared_files': len(before),
                      'validation': 'validation/standalone_rebuild.json', 'manifest_files':len(paths)}, indent=2))


if __name__ == '__main__':
    main()
