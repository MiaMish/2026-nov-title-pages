# Publication preparation — implementation report

Update, 30 November 2026: the author confirmed Pacioli’s **129** figures; the separate manuscript and current package notes/checks are corrected, and that issue is resolved. The original implementation and verification history below is retained; see `pacioli-129-verification.json` for the follow-up checks.

Implemented under the author's explicit approval of the 30 November audit. No repository or release was created; no manuscript edits were made.

## Completed package

- Added `dataset/analysis/` with one reproduction command, the 53-entry claim checklist, accepted frozen Greek-source target inventory, numerical references, methods and tested NumPy/SciPy/Matplotlib dependencies. Seven reviewed Elements models and the separate original 15-estimable-test exploratory family retain the existing estimator, clustering, exclusions and BH procedures. Coefficients, standard errors, intervals, N/cluster counts, odds ratios, p and q are exported.
- Added 46 article outputs: all five numerical manuscript tables and TeX fragments, underlying item/decision inventories, corpus/chart/format/coverage statistics, illustration counts, Euclid-use functions, editorial priorities, joint-profile geography, Clavius/Commandino references, credential/Jesuit summaries, Greek-source claims, ancient authority, explanatory role and statistical reference checks. The main table cells use explicit half-up rounding where the manuscript requires it.
- Reused the retained corpus exporter, logistic fitting function and existing release geography/credential calculators. No historical raw matrices, broad exploratory scans, source downloads, chat batches or development tools were introduced into the deposit. Small necessary reference results and six methodological question/final-author-record crosswalks are publication provenance rather than an archive of the working process.
- Replaced the main README, updated generated CODEBOOK text at generator level, added provenance/reference/rights inventories and a concise author-review checklist, and aligned CFF, prepared deposit metadata and `.zenodo.json`. No DOI or actual publication date is present. Original CC BY/MIT and third-party exceptions remain explicit.

## Commands

From `dataset/`, using Python 3.10 or newer:

```sh
python3 scripts/check_standalone.py
python3 -m pip install -r analysis/requirements.txt
python3 analysis/reproduce.py
```

The first command validates and checks reconstruction from frozen inputs; it refreshes validation/checksums. The last regenerates and checks article results without reconstructing or modifying data. Add `--output /path/to/temporary-results` to preserve distributed reference outputs. `python3 analysis/check_results.py` checks existing analytical outputs. Reconstruction needs only the standard library; analysis needs the separately documented packages.

## Verification

`implementation-verification.json` records a clean copy containing only the package, with inherited Python audit guards actively denying network/DNS access and working/manuscript-repository access. API credential variables were absent. Dependencies were installed beforehand in a new temporary Python 3.12.6 environment; numerical dependencies were NumPy 1.26.4 and SciPy 1.13.1, with Matplotlib 3.9.4. No source fetching, LLM or external API calls occurred during either workflow.

- Standard-library-only isolated reconstruction and validation pass, including a byte-identical rebuild.
- All 53 inventory entries are accounted for: **50 quantitative entries verified**, one facsimile-source entry indexed, one external scholarly-claim entry identified as literature-based, and one close-reading source-number discrepancy flagged for the author.
- All 80 credential-table count cells and their explicit manuscript percentages reproduce. The other manuscript table counts/percentages, selected profile example dates, descriptive statistics and chronological series match the frozen references.
- All seven main model results and all 16 displayed supplementary models (15 estimable) match original references, with rtol 1e-7 / atol 1e-9 for fitted numerical results. The seven-test and original wider correction families remain separate.
- Forty-four numerical/JSON/TeX outputs reproduce byte-for-byte in the isolated copy. PNG/SVG rendering bytes are not a cross-platform reproducibility criterion.
- All **910 protected original files**—all data tables, source texts/images and every existing frozen input—remain byte-identical. All 805 records, 43 inactive records, 762 active membership (272/490), 55,528 annotations and 129 dictionary categories are preserved. No semantic classification, transcription or bibliographic value changed.
- No current package analysis entry point uses obsolete 775/278 population assertions or runtime research paths. Dated historical modules and inputs retain their original scope as provenance.

The historical 23 November baseline remains unchanged. Before/after drift reports and a per-file promotion manifest record these changes; the boundary check's expected drift is not misrepresented as a reconstruction failure or author acknowledgement of a new baseline. `CHANGES.md` records manuscript effects and promotion. `check_base_keys.py` still passes the retained historical research inputs.

## Findings and author decisions still open

1. **Pacioli source number — resolved:** the author confirmed 129; the manuscript's former 139 is corrected. Retained transcription, classifications and corpus membership are unchanged.
2. **Manuscript qualifications:** novelty presentation remains the author's decision. Contributor/target scope, descriptive versus binary denominators, annotation-review attribution, ancient-authority wording and the precise seven-test family are listed with current wording and minimal proposals in `MANUSCRIPT_REVIEW.md`. No unrelated stylistic revisions are proposed.
3. **Rights disposition:** seven study-created transcriptions are explicitly documented. The remaining selected-page rights are unknown for 798 stored records, including 755 active items. The bounded checklist separates 22 author-verified EiP texts, 196 other EiP-associated imports (193 active) and 580 other imports/undocumented origins (540 active), plus catalogue metadata/snapshots and facsimiles. EiP association is not proof of exact text origin, and verification is not redistribution permission. No blanket clearance or permission is invented. Exact IDs/groups are in `dataset/provenance/TRANSCRIPTION_RIGHTS.csv` and `RIGHTS_REVIEW.md`.

Externally cited “dozens of translations,” “more than two hundred editions” and c.300 BCE remain literature claims, not estimates regenerated from this selected corpus. Illustrative image bytes excluded by rights are source-indexed; no unrestricted image availability is claimed.

## Export readiness

The package is technically ready for preparation/export into the independent publication repository: 805 stored records, 762 active items, eleven linked data tables, 792 retained texts, 25 permitted images, frozen input/provenance, reconstruction software and the standalone article-analysis layer. Keep bytecode, OS metadata, virtual environments and temporary verification controllers out of the export.

**It is not yet cleared for public publication:** the author must dispose of the identified imported-text/catalogue rights questions and review the remaining manuscript qualifications. This work does not create or publish that repository or release. The original historical baseline is preserved for the established acknowledgement process.
