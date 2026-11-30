# Private publication export — 30 November 2026

Repository: https://github.com/MiaMish/early-modern-mathematical-title-pages — **PRIVATE**. Local checkout: `/Users/mia/dev/personal/early-modern-mathematical-title-pages`. Candidate commit: `1f178d8`. Two new commits; no working-repository history imported, no tags, GitHub releases or Zenodo publication. The second commit preserves exact CSV bytes under Git line-ending settings; no history was rewritten.

## Package and verification

- 1,030 curated files at repository root; 805 stored records, 762 active (272 Elements / 490 other mathematics), all 43 inactive records retained. Eleven CSV tables, 792 transcription files, 25 existing permitted images, analytical code/results and substantive provenance are preserved.
- Both workflows passed from the independent exported checkout and a fresh GitHub clone. Python audit guards blocked network calls and reads from research/manuscript repositories; credential environment variables were absent. Installed libraries and system fonts remained available. Temporary controllers stay outside the package.
- Standard-library frozen-input reconstruction was byte-identical. All 910 protected data/source/frozen-input files match the pre-export package. All 44 numerical/JSON/TeX outputs match accepted results; 53 inventory entries are accounted for (50 quantitative, two source-indexed and one external scholarly entry), 80 credential cells and all seven main/16 supplementary models pass. Model tolerances: rtol 1e-7, atol 1e-9. Pacioli 129 is resolved; no outstanding numerical reproduction discrepancy.
- All committed Git blobs equal validated bytes; source, publication checkout and fresh clone compare exactly. Git internals, caches, virtual environments, OS metadata and internal research materials are excluded. Metadata/API envelope agree; no DOI/publication date invented.
- Original release-boundary baseline hash is unchanged. Expected historical drift is recorded in before/after checks and approved changes in `../CHANGES.md`; the export does not reset that baseline.

## Rights and remaining decision

The author identifies EiP release 2 (May 2025), directly verified as CC BY-NC 4.0, and confirms independent non-EiP study transcriptions. BnF descriptive metadata uses Etalab Open Licence attribution. Author-validated local metadata confirms 200 identical copy-specific rights statements; no new images or permissions were inferred. Original contributions remain CC BY and code MIT, with explicit third-party exceptions.

**Only unresolved rights question:** establish the source-level redistribution basis for selected USTC metadata/frozen snapshot (existing agreement or source permission). Public access alone was not treated as permission. Keep the repository private pending that decision. See the package's `provenance/RIGHTS_REVIEW.md` for sources and affected materials.

## Reuse and publication

`../EXPORT.md` documents `research/scripts/export_publication.py` for initial export, read-only `--check` and explicit clean-checkout `--update`; it never publishes. Both optional recovered historical JSON inputs remain.

From the publication root:

```sh
python3 scripts/check_standalone.py
python3 -m pip install -r analysis/requirements.txt
python3 analysis/reproduce.py --output /path/to/temporary-results
```

To publish **only on separate author instruction**: resolve USTC and record disposition; confirm manuscript qualifications/final candidate and rerun checks; make GitHub public; link/sync the GitHub account in Zenodo and enable this repository before releasing; publish GitHub tag/release `v1.0.0` from the checked commit; verify the Zenodo archive, metadata and source-licence exceptions; record the actual assigned DOI/date. Do not move an already published tag. The package's `RELEASING.md` gives official references and a manual dataset-deposit alternative. Nothing has been published by this export.
