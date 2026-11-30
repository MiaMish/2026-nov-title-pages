#!/usr/bin/env python3
"""Copy the curated package to an independent checkout; never publish or import history."""
import argparse
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'dataset'
TOP_DIRS = {'analysis', 'data', 'sources', 'scripts', 'results', 'provenance', 'validation', 'LICENSES'}
TOP_FILES = {'README.md', 'RELEASING.md', 'CODEBOOK.md', 'CHANGELOG.md', 'CITATION.cff',
             'LICENSE.md', 'SHA256SUMS', 'datapackage.json', 'zenodo-metadata.json', '.zenodo.json', '.gitignore', '.gitattributes'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', type=Path, required=True)
    parser.add_argument('--source', type=Path, default=SOURCE)
    parser.add_argument('--update', action='store_true', help='Synchronise a clean existing publication checkout, including previously manifested deletions.')
    parser.add_argument('--check', action='store_true', help='Read-only exact package comparison.')
    parser.add_argument('--init-git', action='store_true', help='Initialise a fresh main branch after a new export; no commit/remote/push.')
    parser.add_argument('--manifest', type=Path, help='Write a maintainer transfer report outside the publication checkout.')
    args = parser.parse_args()
    source, dest = args.source.resolve(), args.destination.resolve()
    if source == dest or source in dest.parents or dest in source.parents:
        parser.error('Source and destination must be separate, non-nested trees.')
    if args.check and (args.update or args.init_git): parser.error('--check is read-only')
    if args.update and args.init_git: parser.error('--init-git is for a new export only')
    spec = importlib.util.spec_from_file_location('publication_files', source / 'scripts/publication_files.py')
    policy = importlib.util.module_from_spec(spec); spec.loader.exec_module(policy)
    paths = policy.release_files(source)
    for p in paths:
        parts = p.relative_to(source).parts
        if not (len(parts) == 1 and parts[0] in TOP_FILES or len(parts) > 1 and parts[0] in TOP_DIRS):
            raise ValueError('Unreviewed top-level publication path: ' + p.relative_to(source).as_posix())
    expected = {p.relative_to(source).as_posix(): digest(p) for p in paths}
    sums = {}
    for line in (source / 'SHA256SUMS').read_text().splitlines():
        h, name = line.split('  ', 1); sums[name] = h
    if sums != {k: v for k, v in expected.items() if k != 'SHA256SUMS'}:
        raise ValueError('Source manifest is stale or incomplete; validate the reviewed package first.')
    actual = {p.relative_to(dest).as_posix(): digest(p) for p in policy.release_files(dest)} if dest.exists() else {}
    changes = {kind: sorted(keys) for kind, keys in [
        ('added', expected.keys() - actual.keys()), ('removed', actual.keys() - expected.keys()),
        ('modified', {k for k in expected.keys() & actual.keys() if expected[k] != actual[k]})]}
    if args.check:
        print(json.dumps(changes, indent=2)); return 1 if any(changes.values()) else 0
    if args.manifest and (args.manifest.resolve() == dest or dest in args.manifest.resolve().parents):
        raise ValueError('Maintainer transfer report must remain outside the publication checkout.')
    if actual and not args.update: raise ValueError('Destination is nonempty; use --check or explicit --update.')
    if args.update:
        if not (dest / '.git').is_dir(): raise ValueError('--update requires an independent Git checkout')
        status = subprocess.check_output(['git', 'status', '--porcelain'], cwd=dest, text=True)
        if status.strip(): raise ValueError('Publication checkout has uncommitted changes; preserve/review them before updating.')
        old_sums = {}
        for line in (dest / 'SHA256SUMS').read_text().splitlines():
            h, name = line.split('  ', 1); old_sums[name] = h
        if any(k != 'SHA256SUMS' and k not in old_sums for k in changes['removed']):
            raise ValueError('Refusing to remove a file outside the preceding published manifest.')
    if args.init_git and (dest / '.git').exists(): raise ValueError('Fresh history requested but destination already has Git history')
    dest.mkdir(parents=True, exist_ok=True)
    for name in changes['removed']: (dest / name).unlink()
    for name in changes['added'] + changes['modified']:
        target = dest / name; target.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(source / name, target)
    if {p.relative_to(dest).as_posix(): digest(p) for p in policy.release_files(dest)} != expected:
        raise ValueError('Export bytes differ from source')
    if args.init_git: subprocess.run(['git', 'init', '-b', 'main'], cwd=dest, check=True)
    report = dict(source=str(source), destination=str(dest), changes=changes, files_sha256=expected,
                  fresh_git_history_requested=args.init_git, scope='Curated package only; no source Git history, caches or research tree copied.')
    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(files=len(expected), changed={k:len(v) for k,v in changes.items()}, destination=str(dest)), indent=2))
    return 0


if __name__ == '__main__': sys.exit(main())
