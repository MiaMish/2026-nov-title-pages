# Euclid Title-Page Research

Current active release membership (30 November 2026): **762 items, 272 Elements / 490 other mathematics**. The fixed 30 temporary holds plus 13 separately authorised exclusions remain stored outside active membership. Earlier 278/775-item analysis summaries below describe their dated original populations; use the revised membership for new statistics. Manuscript statistics are being updated separately.

The author-approved standalone article workflow is now in [`../dataset/analysis/`](../dataset/analysis/README.md), with checked current outputs in [`../dataset/results/article/`](../dataset/results/article/). Use `python3 dataset/analysis/reproduce.py` for current publication analyses. The dated research wrappers/results below remain historical; their old population assertions are not the current publication entry point. Publication preparation and remaining manuscript/rights questions are recorded in [`release-control/publication-boundary-audit-2026-11-30/`](release-control/publication-boundary-audit-2026-11-30/IMPLEMENTATION.md).

Research workspace for the Zenodo dataset, extracted from `elements-dh` on 14 November 2026 and separated into this tree on 23 November 2026. Paths in this README and the research guides are relative to `research/`.

## Layout and release boundary

- `data/`: retained historical research inputs and metadata snapshots.
- `scripts/`: report analyses and integrity checks.
- `results/`: the historical report and its tables and figures.
- [`agent-work/`](agent-work/README.md): development history, intake tools and preserved supporting evidence.
- [`release-control/`](release-control/README.md): release baseline, change record and wrap-up policy.
- [`../dataset/`](../dataset/README.md): the separate, self-contained Zenodo package. Research analyses do not update it.

The manuscript lives in a separate repository. Archived writing fragments are historical evidence only. We are wrapping up the dataset: develop analyses here, promote deliberately accepted results and necessary provenance into the release, and correct verified errors with explicit manuscript-impact review. New categories or LLM extraction may become release content when needed for Zenodo; do not add transcriptions or enrichment incidentally during cleanup.

## Start Here

Read [`results/report/report.md`](results/report/report.md). It is the canonical analysis: *The Place of Euclid's Elements in Early Modern Mathematical Print: A Title-Page Ecology*.

Its central conclusion is that the metadata-defined *Elements* corpus functioned as an authoritative demonstrative corpus repeatedly made usable through translation, correction, commentary, selection, explanation, new demonstrations, visual furnishing, institutional authority, and practical adaptation. The strongest contrast is not theoretical versus practical mathematics, but mediation of an authoritative text versus more direct advertisement of practical or procedural application.

The report's appendices, cited tables, and cited figures are beside it. The final audit also incorporated controlled same-person comparisons, Jesuit-marked corpus contrasts, and print-geography findings directly into the report.

Returning after a long break: use [`DATA_GUIDE.md`](DATA_GUIDE.md) to choose the correct dataset and [`RUNBOOK.md`](RUNBOOK.md) to rebuild or extend the analysis.


## Evidence

`data/raw/` contains the retained extraction/classification evidence:

- `title_page_features_larger_corpus.csv`: larger-corpus title-page extraction;
- `title_page_features_reviewed_elements.csv`: manually reviewed Elements-oriented extraction;
- `subject_classifications_new_representatives.csv`: newly classified representative rows (13,899 decisions);
- `title_page_to_subject_representative_map.csv`: reprint/representative mapping;
- `subject_classifications_reviewed_overlap.csv`: the earlier 155-edition reviewed classification evidence, copied unchanged from the original sibling study.

`data/analysis_ready/` contains the five joined matrices consumed by the retained scripts. They are retained because the original exploratory workspace did not preserve one complete script that rebuilds every join from raw inputs. They are therefore the reproducible input boundary for this analysis, not disposable output.

The metadata used by the scripts is frozen locally in `data/metadata/`: `items_print.csv`, `metadata_elements_print.csv`, `cluster_items.csv`, `clusters.csv`, and `title_page.csv`. These are the exact original study versions recovered from Git, not the newer live metadata in `elements-dh`. See [the metadata provenance](data/metadata/README.md).

## Reproduction

From `research/`, follow [RUNBOOK.md](RUNBOOK.md): create a Python environment, install `scripts/requirements.txt`, run `python scripts/check_base_keys.py`, then `python scripts/rebuild_report.py`. All required analysis inputs are local; neither the `elements-dh` checkout nor an online service is required.

Generated scripts may emit additional diagnostic tables; only outputs cited by the report belong in this curated folder.

## Guardrails

- The central corpus is metadata-defined *Elements*, not every title page mentioning Euclid or “elements.”
- Subject classification is multi-label.
- Reprints inherit representative classification unless reprint variation is the object of study.
- Title pages show public presentation, not the full intellectual contents of a book.
- Sparse title pages require controls for place, language, period, format, book coverage, and local title-page fashion.
- Rich social/intellectual tags are navigational classifications; major claims still require close reading.

## Git repository

This independent repository uses branch `main` and is hosted at [MiaMish/2026-nov-title-pages](https://github.com/MiaMish/2026-nov-title-pages). The export starts a new Git history; the original file history remains in `elements-dh` and its source commit is recorded in [DEPENDENCIES.md](DEPENDENCIES.md).

## Current corpus manuscript tables

The [regenerated corpus tables and figure](results/current-corpus/METHODS.txt) use the current active release membership (762 items: 272 Elements / 490 other mathematics), independently of the historical report populations. Rebuild with `python3 research/scripts/build_current_corpus_tables.py` from the repository root.

## Functions of Euclid in other mathematical works

The [completed scoped coding and tables](results/euclid-use/README.md) cover the 52 active other-mathematical items explicitly naming Euclid. Nine overlapping functions are preserved in `data/euclid-use/` and deliberately promoted as the separate `euclid_use_` dataset extension. Rebuild with `python3 research/scripts/build_euclid_use.py` from the repository root. This is agent semantic coding with explicit evidence and uncertainty; author item-level/manuscript review remains pending. The earlier [mediation baseline](results/euclid-mediation/README.md) remains a separate comparison of existing categories; the proposed refined mediation study has not been performed.

## Explicit Elements book coverage

The [active-Elements feature and results](results/book-coverage/README.md) assess whether the selected title explicitly specifies book counts, numbered books or identified ranges. The 278-item population excludes temporary holds and counts retained reprints separately. Authored inputs are in `data/book-coverage/`; the author-requested category and readings are explicitly promoted to the dataset as a separate scoped extension. Rebuild with `python3 research/scripts/build_book_coverage.py`.

## Explicit Clavius references

The [traceable inventory](results/clavius-following/README.md) records 13 explicit Clavius references among 278 active Elements items, including his own editions, across six cities. A separate category records six stronger source-use claims. The author-requested categories and evidence-linked person relationships are deliberately promoted to the dataset; individual agent readings await author review. Rebuild with `python3 research/scripts/build_clavius_following.py`.

## Explicit Commandino references

The [traceable Commandino inventory](results/commandino-reference/README.md) applies the same author-requested broad reference policy to the 278 active Elements items: nine explicit references across five cities, including one accompanying-work reference. Readings and evidence-backed person links are deliberately promoted to the release; individual interpretations await author review. Rebuild with `python3 research/scripts/build_commandino_reference.py`.

## Current adapter-profile printing geography

The [current replacement table](results/adapter-geography/README.md) uses 278 active Elements items and 120 metadata adapter profiles after explicit author assignments, preserving joint strings and a scoped unidentified Basel group. The full extent of one three-item profile remains unassessed because s.l_1650 has no printing place. At the author’s explicit request, fixed study-region mappings, profile/item classifications and methods are promoted to the release as the separate `adapter_profile_print_extent` feature. Rebuild with `python3 research/scripts/build_adapter_geography.py`.

## Printing geography by recorded adapter

The [separate per-adapter analysis](results/adapter-person-geography/README.md) pools joint-profile credits by existing person ID: 125 recorded name identities plus one scoped unidentified group, 315 adapter–item associations over 278 distinct active Elements items. Outputs show overlapping row-distinct counts explicitly. The author-requested mapping category and methods are deliberately promoted to the dataset; the joint-profile table is preserved. Rebuild with `python3 research/scripts/build_adapter_person_geography.py`.

## Advertised institutional credentials by language and type

The [credential language table](results/credential-language/METHODS.txt) tabulates the existing annotation across the 775 active items. The author-requested [institution-type coding](results/credential-types/METHODS.txt) adds six overlapping types for the 312 positive title pages (137 Elements / 175 other mathematics), with evidence, uncertainty and language tables. Authored scheme/readings are in `data/credential-types/`; the author explicitly requested their release promotion on 26 November. The six scoped categories, evidence and two requested presentation tables are now bundled in `dataset/`, while individual agent interpretations and manuscript use remain pending author review. Rebuild with `python3 research/scripts/build_credential_language_table.py` and `python3 research/scripts/build_credential_types.py`.

## Ancient scholarly authority and changing editorial priorities

The author-requested [ancient/Byzantine scholarly-authority extension](results/ancient-authority/METHODS.txt) covers all 775 active items with 80 yes, 673 no, nine uncertain and 13 unassessed decisions. The author confirmed that advertised reliance on ancient commentary/exposition counts; bare names and work lists do not. Research-authored rules/readings are in `data/ancient-authority/`, with explicit screen-negative versus contextual-reading bases, exact evidence and prior witnesses. The authorised extension is separately promoted to the release; the original 23-category core is unchanged and individual readings remain reviewable. Rebuild research readings with `python3 research/scripts/build_ancient_authority_review.py`.

The [temporal indicator analysis](results/editorial-priorities/METHODS_AND_FINDINGS.txt) separately tests existing restoration, philological method, ease, brevity and other indicators, with exact denominators and a recorded-adapter-profile clustering sensitivity. It supports a qualified changing-balance account; restoration's decline is not statistically robust and historical novelty is not a source-reviewed innovation census. Rebuild with `python3 research/scripts/analyze_editorial_priorities.py`. No manuscript was edited.

## Adapter’s advertised explanatory role

The author-requested [full-transcription analysis](results/explanatory-role/METHODS.txt) assesses only 278 active metadata-defined Elements items: 78 yes, 184 no, ten uncertain and six unassessed. All 272 available accepted full transcriptions were read; no extracted-verbs restriction or representative inheritance. The separate `tp_adapter_explanatory_role` extension records credited explanatory contributors, including named early modern source adapters, exact wording, targets and uncertainty. Of 78 positives, 69 concern Elements material directly; other targets remain explicit within the frozen metadata population. Rebuild with `python3 research/scripts/build_adapter_explanatory_role.py`. Release promotion is explicitly requested by the author, separately staged and validated; item-level interpretations and manuscript use await author review.
