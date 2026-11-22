# Assistant commit imported

Imported [elements-dh commit 675d6cda51e876cf9610a685c7adf9a9f9e2a6bb](https://github.com/MiaMish/elements-dh/commit/675d6cda51e876cf9610a685c7adf9a9f9e2a6bb), “metadata edit,” at the author’s request on 21 November 2026. The exact commit was fetched into a temporary Git repository; the original checkout was not changed.

- Recovered `136K7I` (Girard, Amsterdam 1629) and `5ZF83O` (Girard, The Hague 1627) title/imprint texts. Visually inspected the exact committed images. The committed English translations are retained separately in the source audit, outside the release schema.
- Retained the two unchanged ProQuest images in `images/` for development review, outside release media. Their copyright footers are preserved; no new redistribution permission is inferred.
- Adopted the Girard publisher spelling in notes, Alcala’s committed identifying title and equivalent six-book notation, and six applicable source-copy changes.
- Corrected the MPG `868386588` association from Rome 1574 to Frankfurt 1607. Updated the retained Rome MPG record’s stated rights and both-volumes note. Existing inspected title witnesses/reviews remain unchanged.
- Added the Internet Archive source lead for `70Q8M8`; no title transcription was supplied, so it remains missing text.
- Recorded existing decisions confirmed by the commit, bookkeeping-only edits, cluster row reordering and two out-of-population city normalizations without adding items or changing frozen report metadata.

All six changed CSVs have their exact before/after changed rows and Git blob identifiers in [the import audit](../../scripts/inputs/upstream_assistant_commit_675d6cd.json). Source-copy revisions are explicit build overlays; removed and superseded rows remain available in that audit and the frozen snapshot. The two image paths and hashes are also recorded there.

Corpus counts remain 842 retained items, 810 comparison items (259 Elements / 551 other), and 288 Elements geography items. Transcriptions increase from 808 to 810; matching/corrected leaves increase from 753 to 755. The original assistant missing-text list decreases from 16 to 14. Source conflicts remain 13; existing semantic reviews remain unchanged and the recovered texts await semantic review.

Dataset/review validation, metadata and coverage audits, CSV-derived analysis and root frozen-input checks passed. An isolated standalone build reproduced 19 generated outputs byte-for-byte and passed both validators. Output hashes and limitations are in [validation.json](validation.json).
