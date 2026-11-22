#!/usr/bin/env python3
"""Assemble a frozen local deposit and verify an isolated standalone rebuild.

Maintainer utility. Never uploads or publishes anything.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ['align_segments.py', 'audit_metadata.py', 'audit_semantic_coverage.py',
           'build_dataset.py', 'historical_rules.py', 'model.py',
           'reconcile_manuscript_numbers.py', 'reproduce_paper_numbers.py', 'validate_dataset.py']
EXCLUDED_INPUTS = {'semantic_followup.json', 'ustc_notification_queue.json'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(folder, script, *arguments):
    return subprocess.run([sys.executable, 'scripts/' + script, *arguments], cwd=folder,
                          check=True, capture_output=True, text=True).stdout


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): digest(p) for p in sorted(folder.rglob('*'))
            if p.is_file() and '__pycache__' not in p.parts and 'review' not in p.relative_to(folder).parts}


def main():
    raise SystemExit("Archived exporter for the superseded releases/ layout. Use dataset/ directly; see dataset/README.md.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--metadata', type=Path, required=True)
    args = parser.parse_args()
    freeze = json.loads((ROOT / 'scripts/inputs/release_freeze.json').read_text())
    assert freeze['status'] == 'frozen_for_author_review'
    coverage = json.loads(run(ROOT, 'audit_semantic_coverage.py'))
    assert coverage['pending_active_category_review_items'] == 0
    package = json.loads((ROOT / 'datapackage.json').read_text())
    assert package['version'] == freeze['version']
    output = args.output.resolve()
    assert not output.exists(), 'Use a new output directory; existing artifacts are never overwritten.'
    output.mkdir(parents=True)
    stage = output / ('euclid-title-pages-' + freeze['version'])
    stage.mkdir()
    for name in ['README.md', 'CODEBOOK.md', 'CHANGELOG.md', 'LICENSE.md', 'datapackage.json', 'CITATION.cff']:
        shutil.copy2(ROOT / name, stage / name)
    for name in ['data', 'sources', 'LICENSES']:
        shutil.copytree(ROOT / name, stage / name)
    (stage / 'scripts/inputs').mkdir(parents=True)
    for name in SCRIPTS:
        shutil.copy2(ROOT / 'scripts' / name, stage / 'scripts' / name)
    for source in (ROOT / 'scripts/inputs').rglob('*'):
        if source.is_file() and source.name not in EXCLUDED_INPUTS:
            target = stage / source.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    # Rebuild the asset manifest after selecting deposit inputs.
    run(stage, 'build_dataset.py')
    (stage / 'analysis').mkdir()
    numbers = run(stage, 'reproduce_paper_numbers.py')
    (stage / 'analysis/paper_numbers.json').write_text(numbers)
    run(stage, 'reconcile_manuscript_numbers.py', '--output-dir', 'analysis/manuscript_reconciliation')
    (stage / 'analysis/README.md').write_text(
        '# Reproducible paper-facing calculations\n\n'
        '`paper_numbers.json` reports explicit release populations, historical lexical outputs and separately identified reviewed categories. '
        '`manuscript_reconciliation/claims.csv` provides manuscript locations, existing statements, counting units, populations, supported numbers, definitions and proposed revisions. '
        'Several calculation rows can support one manuscript statement. The source manuscript is identified by hash and is not included or edited.\n\n'
        '`manuscript_reconciliation/calculation_evidence.json` enumerates contributing item IDs, source coverage and matched comparison strata. '
        'Historical lexical measures are retained for reproduction; author-approved reviewed categories are the proposed primary paper evidence. '
        'Binary rates use category-specific yes/no denominators; uncertain readings and missing-source coverage are separate. '
        'Literal metadata profiles are not individual people, and printing cities do not establish circulation.\n\n'
        'From the package root, run `python3 scripts/reproduce_paper_numbers.py` and '
        '`python3 scripts/reconcile_manuscript_numbers.py --output-dir analysis/manuscript_reconciliation`. '
        'The packaged reconciliation runs without access to the manuscript.\n')
    validation = {'package_validation': run(stage, 'validate_dataset.py').strip(),
                  'scope_coverage': json.loads(run(stage, 'audit_semantic_coverage.py'))}
    shutil.rmtree(stage / 'review', ignore_errors=True)
    # Only this assembled tree is copied. No original checkout, image store,
    # development attachments, manuscript or network service is available here.
    with tempfile.TemporaryDirectory(prefix='euclid-release-rebuild-') as temporary:
        isolated = Path(temporary) / 'dataset'
        shutil.copytree(stage, isolated)
        before = snapshot(isolated)
        run(isolated, 'build_dataset.py')
        validation['isolated_validation'] = run(isolated, 'validate_dataset.py').strip()
        assert run(isolated, 'reproduce_paper_numbers.py') == numbers
        run(isolated, 'reconcile_manuscript_numbers.py', '--output-dir', 'analysis/manuscript_reconciliation')
        after = snapshot(isolated)
        assert before == after, 'Standalone rebuild changed packaged files: ' + str(sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k)))
        validation['standalone_rebuilt_files'] = len(before)
        validation['standalone_byte_identical'] = True
    assert not (stage / 'review').exists()
    assert not any(p.suffix.lower() in {'.png', '.jpg', '.jpeg', '.jp2', '.tif'} and 'sources/images' not in p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file())
    (stage / 'analysis/release_validation.json').write_text(json.dumps(validation, ensure_ascii=False, indent=2) + '\n')
    manifest = '\n'.join(digest(p) + '  ' + p.relative_to(stage).as_posix() for p in sorted(stage.rglob('*')) if p.is_file() and '__pycache__' not in p.parts) + '\n'
    (stage / 'SHA256SUMS').write_text(manifest)
    archive = output / (stage.name + '.zip')
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(stage.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                z.write(p, stage.name + '/' + p.relative_to(stage).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert not any('/review/' in n or '__pycache__' in n for n in z.namelist())
    shutil.copy2(args.metadata, output / 'zenodo-metadata.json')
    (output / 'SHA256SUMS').write_text(digest(archive) + '  ' + archive.name + '\n' + digest(output / 'zenodo-metadata.json') + '  zenodo-metadata.json\n')
    print(json.dumps({'archive':str(archive), 'metadata':str(output / 'zenodo-metadata.json'), 'standalone_byte_identical':True}, indent=2))


if __name__ == '__main__':
    main()
