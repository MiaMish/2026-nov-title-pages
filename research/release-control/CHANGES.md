# Release change record

## 23 November 2026 — author-requested removal of Chinese editions

- Authorization: the author explicitly requested removal of the Chinese editions in the repository chat. This is a deliberate release-scope revision, not a factual correction or incidental baseline refresh.
- Selection: the released `data/items.csv` language field identifies exactly `Beijing_1607`, `Beijing_1611` and `Beijing_1629` as Chinese. Removed all three from current release tables and distributed transcriptions. No surviving item-linked row was changed. Unused person/place records were dropped by the normal rebuild.
- Provenance: preserved the original selected-input snapshot, source comparisons and author-verification records. `dataset/scripts/inputs/chinese_edition_exclusions_2026-11-23.json` records the decision, previous membership freeze, previous release freeze and all three former semantic readings. Current curation, explicit membership sets, expected counts and release input hashes were deliberately revised to implement this instruction. The release-control baseline remains unchanged pending author acknowledgement of these consequences.
- Release counts: items 822 → 819; comparison representatives 777 → 775; Elements comparison representatives 256 → 254; other mathematical comparison representatives unchanged at 521; Elements geography items 285 → 282. Beijing_1611 belonged to geography but not the comparison population. These overlapping populations must not be added.
- Complete semantic reviews 778 → 775: image-based reviews unchanged at 754; author-verified text reviews 24 → 21. Outside verified-text scope remains 44. Source-copy rows 1,259 → 1,256; distributed transcriptions 808 → 805; permitted images unchanged at 25. All original copy histories remain in bundled provenance. Released language coverage 10 → 9 and place records 95 → 94 (Beijing removed).
- Manuscript follow-up: the separate manuscript repository has not been changed. For the verified-text comparison subset, 734 → 732 title pages, comprising Elements 245 → 243 and other mathematics unchanged at 489. Recalculate its semantic percentages, chronological tables, geography/language coverage and figures against the intended explicit population; Elements and pooled denominators change, while the other-mathematics population does not. Claims of ten-language coverage and inclusion of Chinese/Beijing examples need revision. Nine remaining languages alone does not establish a Europe-only corpus. Actual manuscript changes and author acknowledgement remain pending.
- Historical research inputs, base keys, metadata checksums and reports remain unchanged, with their separately frozen populations. No live metadata refresh, enrichment or reclassification was performed.
- Validation: staged and rebuilt the proposed package in isolation before promotion; standalone validation reproduced it byte-for-byte. Compared every surviving item-linked table row with the previous release. Research base-key checks passed. Post-change boundary checks are expected to report this documented drift rather than accept a new baseline.

## 23 November 2026 — repository separation

- Moved research inputs, scripts, reports and development archives under `research/`; the release remains `dataset/`.
- Removed active manuscript dependencies from research checks and made historical import tools accept external manuscript paths. Preserved the author's writing deletions and existing local archival evidence.
- Dataset changes: updated README navigation and wrap-up policy; removed obsolete active-writing references; refreshed `SHA256SUMS` for the documentation edit.
- Data, source assets, classifications, schemas, memberships, denominators and manuscript numbers: unchanged, checked against pre-move file digests.
- Established the baseline for future release drift checks. No new transcription, enrichment or factual correction was applied.
