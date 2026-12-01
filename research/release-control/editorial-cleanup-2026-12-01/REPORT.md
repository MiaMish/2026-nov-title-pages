# Final editorial and packaging review — 1 December 2026

Reviewed all 12 current Markdown documents and the complete 1,030-file package. This was an editorial/packaging pass; scientific methods, classifications, membership and established source-rights decisions were not reopened.

Publication commit: `1bf3106` (public repository).

## Changes

- Rewrote README for external researchers, using the new standalone dataset title, Mia Joskowicz and version 1.0.0. Access, joins, both reproduction workflows, agent/author attribution and reuse conditions remain explicit.
- Reworked the CODEBOOK generator: current corpus/scope and historical populations are separate; explicit book coverage and named references have distinct headings; every table lists primary/foreign keys and every field lists its definition and permitted values where enumerated. The complete category dictionary remains authoritative for category meanings, values and coverage.
- Updated CITATION.cff, .zenodo.json, generated datapackage identity and supporting documentation. The article title is descriptive context. No DOI, date or author identifier invented. The generator reads release identity from .zenodo.json; frozen historical inputs are unchanged. Version comparison normalises only the historical v-prefix.
- Preserved the former CHANGELOG verbatim and the superseded codebook narrative in `dataset/provenance/DEVELOPMENT_HISTORY.md`. Replaced the root changelog with concise version 1.0.0 notes.
- Removed distributed RELEASING.md; its original bytes are retained at `research/release-control/PUBLICATION_RELEASING_HISTORY.md`. Short MAINTAINING.md documents future maintenance without obsolete visibility/authorisation instructions.
- Removed the redundant zenodo-metadata.json wrapper. No reconstruction, validation or analysis code reads it. .zenodo.json is authoritative; MAINTAINING documents on-demand API-wrapper generation outside the package. Updated export rules accordingly. Other frozen inputs, reference outputs and provenance are necessary retained research materials; no additional removal was justified.
- Current specialist Markdown no longer presents resolved questions, audit tasks or preparation status as outstanding work. Remaining uncertainty wording defines actual data states. Historical wording remains explicitly historical. USTC acknowledgement and actual author-directed inclusion basis are preserved; no new licence or permission assigned.

## Verification

- Source and exported checks passed: standard-library reconstruction is byte-identical; exported article reproduction runs with research/manuscript access and network denied. All 53 inventory entries accounted for (50 quantitative, two source-indexed, one external scholarly), 80 credential cells, seven main and 16 supplementary model references pass.
- All 910 original data/source/frozen-input files and all 48 substantive analytical outputs, including images, are byte-identical to the starting package. Only the analytical input/code fingerprint manifest changed. Membership remains 805 stored / 762 active (272 Elements / 490 other mathematics).
- Reviewed 58 Markdown links and checked every relative target and local anchor: zero broken relative links. All JSON files parse. Reviewed status-word search retains only historical events or real methodological limitations.
- CFF 1.2.0 schema passed. Full .zenodo.json passed the current official Zenodo MetadataSchema; legacy fields also passed its published legacy JSON Schema, which predates the supported version field. Current schema validation covered version. Validator defaults stayed in memory and were not written to the package. Title, creator and version agree across current metadata. Schemas and fingerprints are recorded in metadata-validation.json; temporary schema tools are outside the deposit.
- Generated documentation, asset manifest, validation records and SHA256SUMS refreshed. Export comparison is exact. Historical release-boundary baseline is unchanged; expected drift is recorded rather than reset. Working and publication repositories are synchronised.

No remaining editorial or packaging blocker was identified. The repository is ready for its initial release; no GitHub release or Zenodo publication was created by this work. Exact changed/removed/added paths and dependency decisions are in editorial-verification.json; export bytes are in transfer.json.
