# Release boundary

`../../dataset/` is the release package. This directory is maintainer material outside the deposit.

`dataset-baseline.json` records SHA-256 digests for every release file at the structural reorganization on 23 November 2026. The checker reports added, removed and modified files, including documentation and provenance; Python bytecode caches are excluded. This baseline is not a published Zenodo version or a replacement for the dataset manifests.

## Working toward release

- Add analyses under `research/`, with explicit inputs and denominators. Research work must not write to the release as a side effect.
- Keep existing coverage by default. Do not add transcriptions or enrichment incidentally during wrap-up.
- Work on proposed categories, LLM semantic extraction and other analyses in `research/` first. When the author decides the results are needed for Zenodo, explicitly promote accepted outputs and necessary schemas, methods, provenance and reproducibility inputs into `dataset/`. Record the purpose and manuscript impact; exclude scratch runs and rejected variants.
- Correct verified errors in bounded changes. Record evidence, item IDs, old/new values and consequences for memberships, denominators, tables and manuscript claims in `CHANGES.md`. Explicitly record unknown effects or pending manuscript follow-up.
- Validate corrections and rebuild in isolation before applying generated outputs to `dataset/`. Review the complete release diff and refresh `dataset/SHA256SUMS` for the reviewed package.
- Bring substantive release changes and manuscript effects to the author. Update the baseline only after the author has acknowledged them, preserving the change record. The checker intentionally has no accept/update switch.

## Checks

From the repository root:

```sh
python3 research/scripts/check_dataset_boundary.py
python3 research/scripts/check_dataset_boundary.py --validate
```

Both read the original release. With `--validate`, existing standalone checks run in a temporary copy, including schema/evidence checks, audits and a second isolated byte-identical rebuild. Original dataset files and checksums are not rewritten.

Historical report populations (909 title pages, 843 representatives, 286 Elements representatives and 320 geography items) remain preserved. The current release stores 805 bibliographic records, but the author explicitly placed 30 imported-text items temporarily outside the corpus on 23 November. Default active corpus counts are 762 comparison items (272 Elements / 490 other mathematics) and 272 Elements geography items. On 30 November the author separately excluded 13 items lacking usable full title-page transcriptions; see `dataset/scripts/inputs/full_transcription_corpus_exclusions_2026-11-30.json`. All records remain preserved. Every other retained reprint remains separately counted. See `dataset/scripts/inputs/temporary_corpus_hold_2026-11-23.json` from the repository root. The original release baseline had 822 items and representative-based comparison counts; it is retained as a historical drift reference. Never substitute historical research populations for current release item memberships.
