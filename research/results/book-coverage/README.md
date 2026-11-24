# Explicit Elements book coverage

Author-requested feature `tp_book_coverage_explicit`, 24 November 2026. Population: **278 active Elements items**, with retained reprints counted separately and fixed temporary holds excluded. Other mathematics is outside scope.

Inputs: current `dataset/data/items.csv`, `title_pages.csv`, membership decisions in `annotations.csv`, existing `scripts/inputs/semantic_review.json`, the fixed hold input, and unchanged selected title transcriptions. Exact input hashes, per-item text hashes and prior witnesses are in [review.json](../../data/book-coverage/review.json); the definition and boundaries are in [scheme.json](../../data/book-coverage/scheme.json). These are new research inputs; no historical frozen matrix is replaced.

Codex individually read all 272 available complete own-item title texts and relevant existing reviews. Six absent/unusable title witnesses remain unassessed. No source enrichment, fresh image inspection or new transcription was performed. Exact evidence is exported with Unicode code-point offsets; phrase matching locates authored evidence only and does not assign decisions. The original 23-category core remains unchanged. Agent semantic readings are not independent human double coding.

| Decision | Items |
|---|---:|
| Yes | 181 |
| No | 91 |
| Uncertain | 0 |
| Unassessed | 6 |
| Total active Elements | 278 |

Yes/no denominator: **272**, with **181/272 = 66.5%** positive. Across all active Elements, **181/278 = 65.1%**. Do not treat uncertain or unassessed as no.

Counts and identified numbered books/ranges qualify, including full fifteen-book counts, numbered appended Elements books, explicit source-book coverage of extracts and advertised counts of Euclidean adaptations. Volume numbers, proposition counts, unrelated works and unspecified all/remaining books do not. This category measures what the title advertises, not the actual contents or metadata book coverage.

Author resolution, 24 November 2026: `Lyon_1557`, `Geneva_1610` and `Uppsala_1642` are **yes**; `Rome_1695` is **no**. The exact author instruction and all four previous uncertain readings, including their evidence, are preserved in the review input. These decisions apply only to this feature, leaving the existing selection/extraction category unchanged. There are no remaining uncertain decisions. Unassessed: `70Q8M8`, `8DP4C1`, `Venice_1482`, `Vicenza_1491`, `ZNLALU`, `s.l_1650`.

Rebuild: `python3 research/scripts/build_book_coverage.py`. The script validates scope, text hashes, prior witnesses and evidence before exporting [item_readings.csv](item_readings.csv) and [summary.json](summary.json); it never assigns classifications or writes to the release.

Promotion: the author explicitly requested a schema addition and a run restricted to active Elements. The authored scheme/readings and required rebuild/validation code are promoted to `dataset/` as the separate scoped feature. The four decisions above are explicitly resolved by the author; remaining individual agent readings and manuscript effects still await author review. No manuscript file has been changed.
