> Historical checkpoint. Its releases/ and dataset/review/ paths were superseded by the layout cleanup. See agent-work/README.md for current locations.

# First-release checkpoint

Development notes; excluded from the deposit. Completed 22 November 2026.

The v1.0.0 package is ready for author review. Nothing has been published to Zenodo and no external notification has been sent.

## Frozen populations and coverage

- 822 retained items, 1482–1705.
- 777 comparison representatives: 256 Elements / 521 other mathematics.
- 285 Elements geography items; these populations overlap.
- 778 complete 23-category readings: 754 inspected images and 24 complete author-verified EiP texts without local images. No pending or partial eligible readings.
- 44 outside verified-text scope: 30 unverified/no-local-image records, nine missing usable texts, five absent/excluded title pages.
- 808 transcriptions, 25 permitted images, 21 aliases and 1,259 preserved source-copy rows.

The author confirms EiP text verification without a local image, the completeness of the three Chinese headings, and volume 1 selection for Florence_1690 and Rouen_and_Paris_1685. Broad symbolic language includes terminology signs, abbreviations and calendrical notation. Author-approved uncertain interpretations remain explicit.

## Deliverables

All paths below are relative to the research repository.

- Upload ZIP: `releases/v1.0.0/euclid-title-pages-v1.0.0.zip`
- Metadata: `releases/v1.0.0/zenodo-metadata.json`
- Unpacked package: `releases/v1.0.0/euclid-title-pages-v1.0.0/`
- Reconciliation inside that package: `analysis/manuscript_reconciliation/claims.csv` (321 calculation rows, sometimes several per claim), with calculation evidence and contributing IDs.
- Validation inside the package: `analysis/release_validation.json`.
- Archive inspection and checksums: outer `archive_inspection.json` and `SHA256SUMS`.

Creator: Joskowicz, Mia. Version: v1.0.0. Research contributions: CC BY 4.0; code: MIT; third-party rights remain separate. No DOI invented. Manuscript files are unchanged; their source hash is recorded in `manuscript_claim_source.json`.

## Validation and future work

Frozen-base checks, dataset/review validators, coverage/metadata audits and applicable analyses pass. The final isolated rebuild reproduced 921 packaged files and calculation outputs byte for byte. Actual archive inspection verified all 922 manifest entries, ZIP integrity, 25 permitted images, metadata agreement and exclusion of working notes/development review material.

Archive SHA-256: `3b667353b555946d198e7e62fbf3e7da687f14dbc1e70b273d74c1fd97796a86`.

Memberships/counting rules: `dataset/scripts/inputs/release_population_freeze.json`. Version/core-input hashes: `dataset/scripts/inputs/release_freeze.json`. Author decisions and superseded inputs remain in the input audits. Earlier working notes and checkpoints remain development history under `dataset/review/`.

The proposed paper revisions use reviewed categories as primary evidence, preserve lexical measures separately, retain the vague translation ballpark, replace person totals with literal profiles, remove the claimed controlled Latin advantage, and use category-specific language/period observations. Spanish credential rates are calculated by language. Named-reference claims use selected sets and explicit roles. No manuscript edits were made.

Do not publish without explicit author instruction. Optional enrichment remains optional. Future substantive corrections should create a new version and an explicit updated freeze; preserve this assembled v1.0.0 artifact.
