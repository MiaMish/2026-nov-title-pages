# How other mathematical works use Euclid

Completed agent semantic reading, 23 November 2026. These are newly authored decisions, not a recount of the existing 23 categories. Independent human double coding was not performed.

Population: 52 active other-mathematical items with existing `tp_euclid_named=yes`, including four names/citations documented in image-only prior evidence. The wider active other-mathematical corpus is 497 items: 490 reviewed and seven lacking complete verified title-page reviews. All retained reprints count separately. Elements and the 30 held records are outside this study.

| Function | Yes | No | Uncertain | Yes / (yes + no) |
|---|---:|---:|---:|---:|
| Authority | 7 | 45 | 0 | 7/52 = 13.46% |
| Foundation | 25 | 27 | 0 | 25/52 = 48.08% |
| Methodological model | 3 | 49 | 0 | 3/52 = 5.77% |
| Extraction or incorporation | 19 | 33 | 0 | 19/52 = 36.54% |
| Practical foundation | 21 | 31 | 0 | 21/52 = 40.38% |
| Reorganization | 6 | 46 | 0 | 6/52 = 11.54% |
| Correction or contestation | 3 | 48 | 1 | 3/51 = 5.88% |
| Interpretation | 15 | 36 | 1 | 15/51 = 29.41% |
| Accompanying work | 7 | 45 | 0 | 7/52 = 13.46% |

Functions overlap; totals must not be added. Every eligible item has nine decisions. No means no qualifying advertised function under the operational rule, not absence from the whole book.

Items without a positive function: D40ZCO, Hardy-1, P3JCQH, ustc-60. Do not force bare identification or a negative comparison into a positive category.

## Interpretive boundaries

- Authority requires more than naming: a standard/warrant or a documented named exemplar portrait. Iconographic positives are separately labelled.
- Foundation concerns a source basis or prerequisite for another project. A primary Euclidean text or a treatise merely titled De ratione Euclidea is not automatically a positive.
- Methodological model concerns adoption of a Euclidean procedure, not a newly invented method applied to Euclid.
- Extraction includes explicit derivation/reuse of material; subtype proposition_citation identifies a diagram citation rather than claimed verbatim reproduction.
- Practical foundation includes expressly instrumental solution targets and expressly practical Euclidean geometry; these are distinct subtypes, not necessarily foundations in a strict logical sense.
- Accompanying work includes both attributed Euclidean works and separately identified derived treatments. Keep these subtypes separate when interpreting the total.
- Interpretation of interpretatae in bib-24 remains uncertain between linguistic translation and exposition. ustc-60 remains uncertain for correction/contestation because its target is a purported translation.
- Hardy-1 names Euclid I.47 to deny reliance on it. That is not coded as a positive foundation; its special negative relation is preserved in the item note/subtype.
- Bibliographic categories remain frozen even when a title presents a Euclidean text as its primary work. This analysis does not silently reclassify those items.

## Evidence and reproduction

The reading uses complete distributed transcriptions and explicit prior own-leaf review records. No new image inspection, source witness or transcription is claimed. Literal text evidence has exact Unicode offsets; four image-only cases retain the previous evidence reference and witness digest. Negative decisions carry a scope locator and item-specific reading note.

Read [items.csv](items.csv) for one row per item and [decisions.csv](decisions.csv) for all 468 decisions, wording and rationales. [summary.csv](summary.csv) contains the counts. The authoritative authored inputs are [scheme.json](../../data/euclid-use/scheme.json) and [review.json](../../data/euclid-use/review.json). Rebuild with `python3 research/scripts/build_euclid_use.py` from the repository root. The exporter validates the exact population, nine decisions per item, current transcription hashes, prior witness metadata, values and literal offsets. It does not generate semantic decisions.

## Manuscript implications

This adds a scoped overlapping functional analysis; it does not change the 775 active corpus items (278 Elements / 497 other mathematics), the 805 stored records, the 23-category core scheme or existing mediation rates. Use these rates only for the 52 explicit-Euclid other-mathematical title pages. They are descriptive item frequencies, not independent inventions or general readership/contents claims. The separate manuscript has not been edited; any use of the new categories/results requires the author’s substantive review.
