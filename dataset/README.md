# Title-page companion dataset

For **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**, by Mia Joskowicz.

Status: v1.0.0 prepared for author review; memberships and counting rules are frozen. No Zenodo deposit has been published by this workflow.

## Contents and counting units

**The active corpus currently contains 775 items: 278 Elements and 497 other mathematical books.** These are the default numbers to report when asked how many items the corpus contains. The Elements print-geography population is 278 items.

The package stores 805 bibliographic records. By explicit author decision, the fixed 30 items listed in `scripts/inputs/temporary_corpus_hold_2026-11-23.json` are temporarily outside the corpus because their imported transcriptions have not been verified. Their records, texts and provenance remain available for possible reinstatement, but they do not count in corpus totals, comparisons, geography or rates. Do not describe 805 stored records as the active corpus size. This hold does not remove the other 13 active items lacking usable TP transcriptions.

Reprints remain separate counted items unless explicitly placed on hold by the author. Duplicate removal requires matching year, publisher, adapter and printing place for the same work/edition; different printing places are separate items and missing fields are not a match. Twenty duplicate identifier mappings remain as correction provenance. The 14 nonmathematical witnesses, three Chinese editions and `1QQS64` were removed from current tables and media by explicit instruction; original imports and decisions remain historical provenance. `ustc-38` remains separate from `ustc-9` because their retained publisher readings conflict.

The legacy flags `in_comparison_1482_1705` and `in_elements_representatives_1482_1705` identify active comparison/Elements items, including reprints but excluding the fixed author temporary holds. Historical representative filtering is not used. Historical reports and lexical measures retain their own original populations. See `scripts/inputs/item_counting_policy_2026-11-23.json`.

`data/items.csv` contains bibliographic items; `title_pages.csv` records each selected leaf and its source status; `title_page_sources.csv` preserves copy-specific access and rights records. `annotations.csv`, `segments.csv` and `annotation_evidence.csv` distinguish decisions from exact supporting spans. The machine-readable schemas, table counts and checksums are in `datapackage.json`; field definitions are in `CODEBOOK.md`.

The 23 approved categories are overlapping. “Symbolic language or algebraic method” is deliberately broad: advertised terminology signs, abbreviations and calendrical notation qualify without implying an algebraic proof procedure. Production categories prefixed `tp_` are item-specific readings of each identified own leaf. Each reading records its reason, exact wording and offsets where aligned, with a transcription hash and, for image-based readings, a witness hash. Visual-only wording remains explicitly image-located. Text-only records carry a null image digest and explicitly record no image inspection. No classification is inherited from another publication. Coverage is 762 complete reviews: 740 from inspected own images and 22 from complete EiP title texts verified by the author without local images. The three Chinese-language Beijing editions (1607, 1611 and 1629) are excluded by author instruction dated 23 November 2026; their historical readings remain provenance only. The author selects volume 1 for the two retained multi-volume imports. Of the 43 records without complete verified-text coverage, 30 are temporarily outside the active corpus; the remaining 13 active items lack usable transcriptions or have absent/excluded title pages. Missing coverage does not mean a negative finding. Uncertainty is an assessed interpretation, distinct from missing coverage; binary rates use category-specific yes-plus-no denominators.

Institutional credentials include explicit court, civic and academic appointments, with subtypes recorded; an occupational title alone does not establish an institutional affiliation.

The image and verified-text readings were made by research agents under the author-approved scheme. The author supplied source corrections and resolved specified interpretation and scope boundaries; this is not independent human double coding of every annotation. `scripts/inputs/semantic_review.json` preserves the readings. Scheme definitions and author decision records are bundled beside it.

The author-requested Euclid-use extension adds nine overlapping functions only for the 52 active other-mathematical items whose title leaves explicitly name Euclid. These use `euclid_use_` category IDs in `data/annotations.csv`, with definitions in `data/classification_scheme.csv`. The existing 23-category `tp_` core is unchanged. Full agent readings, rationale, subtypes and prior-witness references are in `scripts/inputs/euclid_use_review_2026-11-23.json`; the extension scheme is beside it. All 52 items have nine decisions; items outside this scope receive no extension rows. Four items name Euclid in previously inspected image-only labels/citations, explicitly referenced without claiming a fresh image inspection. These are agent semantic readings, with author item-level and manuscript review pending. Accompanying-work subtypes distinguish attributed Euclidean works from separate derived treatments. No transcription, bibliographic category or corpus membership changed.

The author-requested `tp_book_coverage_explicit` feature is a separate scoped extension for the **278 active Elements items only**. It records explicit title-leaf counts, numbered books or identified ranges/sets of the Elements books presented, including full fifteen-book counts and numbered appended books. It is distinct from metadata `elements_books` and the broader selection/extraction category. Agent readings of the 272 available own-item title texts give 181 yes, 91 no and no uncertain decisions; 6 absent/unusable title witnesses remain unassessed. The binary denominator is 272 (181/272 = 66.5%); 181/278 = 65.1% of all active Elements. No feature assignments are exported for held records or other mathematical books. Definitions, the author request, exact evidence spans, offsets, text hashes and prior witness records are in `scripts/inputs/book_coverage_scheme_2026-11-24.json` and `book_coverage_review_2026-11-24.json`. This pass adds no transcription or fresh image inspection. The author resolved the four initially uncertain readings (Peletier 1557/1610 and Gestrinius 1642: yes; Borelli 1695: no), with previous readings preserved in provenance. Remaining individual agent readings and manuscript use await author review; the original 23-category core and existing decisions remain intact.

The author-requested Clavius extension populates the existing has_clavius_reference category for 278 active Elements items: 13 explicit named references, 259 negative findings and six absent/unusable title texts unassessed. Own editions and collected works count in this broad definition. Cities: Rome 5, Cologne 3, Frankfurt 2, Graz 1, Amsterdam 1, Mainz 1. The author confirmed two Rome 1629 citation keys refer to one item. A separate tp_clavius_source_following category records six explicit source-use claims (266 no, six unassessed), distinguishing collation, abridgment and Amsterdam’s appended-sixteenth-book translation. Positive references have evidence-backed author_presenter (seven own-author titles) or source_author (six source-use titles) relationships to the existing Christopher Clavius person. Exact wording, offsets, text hashes, prior witnesses, subtypes, author request/clarifications and screening methods are bundled in scripts/inputs/clavius_following_scheme_2026-11-25.json and clavius_following_review_2026-11-25.json. All 272 accepted own-item texts were screened and 13 name candidates read in context, with prior semantic records checked for additional evidence. No fresh image inspection, transcription or corpus expansion; individual agent interpretations and manuscript use await author review. No broad-reference assignments are exported outside active Elements.

The author-requested Commandino extension populates has_commandino_reference over 278 active Elements items, using the same broad named-reference policy as Clavius: nine yes, 263 no, six unassessed. Cities: Pesaro 3 (1572 and two distinct 1619 items), London 2 (1620, 1661), Naples 2 (1679, 1702), Urbino 1 (1575), Oxford 1 (1701). London_1661 concerns an advertised accompanying Divisions treatise, not an assertion that its Elements text follows Commandino. References include own translation/commentary, commissioned/revised vernacularization and source-version claims. Each positive has literal evidence, Unicode offsets, text hash, prior witness and an evidence-backed relationship to the existing Federico Commandino person (four author_presenter, four source_author, one editor). Definitions, author request, screening method, subtypes and readings are in scripts/inputs/commandino_reference_scheme_2026-11-25.json and commandino_reference_review_2026-11-25.json. No new image inspection, transcription, corpus membership change or assignment outside active Elements. Individual agent interpretations and manuscript wording await author review.

Historical lexical measures and the recovered eight-way heuristic remain separately identified. They reproduce retained analytical decisions and computational triggers; they are not verified semantic readings. The recovered predicates replay 30,856 historical decisions. Own-item versus representative-feature disagreements remain explicit in the replay audit. Historical report memberships and newer release memberships are not interchangeable. Source-reviewed rates must use current item memberships and category-specific assessed denominators, without inheriting a representative’s classification for its reprints.

The first-release model contains only populated research tables. Person authority links and regional grouping tables are omitted because those optional enrichments were not undertaken. Original-to-canonical merge mappings remain in the rebuild provenance, not a separate `data/item_aliases.csv` resource.

## Illustration presence

`title_pages.csv` uses `has_illustration`: `yes`, `no`, `image unavailable`, or blank for not assessed. `unknown` is reserved for an assessed but unresolved interpretation. The author-approved Elements gallery audit counts relevant pictorial imagery and mathematical diagrams: 30 yes, 217 no and 31 image unavailable. Cologne_1602 is included by explicit author decision. Reprints count separately. Venice_1482 is no because its diagram-bearing Book I opening is not a title page. Image unavailable describes the audited gallery, not missing package media or worldwide availability. Existing explicit readings outside Elements are retained; illustration review does not extend transcription verification. Exact witnesses, hashes, decisions and methods are in `scripts/inputs/illustration_review_2026-11-23.json`.

## Sources and provenance

The frozen selected input `scripts/inputs/research_inputs.json` is the reproducible boundary. The original research workspace did not preserve a complete raw-to-matrix reconstruction. The package rebuilds the released tables from this retained snapshot and explicit additive corrections; it does not claim to reconstruct the original exploratory process.

Source identity, selected-witness hashes and corrections are recorded in `source_comparison.json` and `source_evidence.json`. Image-based source comparison establishes title/work and available-imprint agreement, not exhaustive diplomatic proofreading or original physical-copy provenance. Author-verified EiP text is a distinct source status and does not claim a new image examination. Original imports, superseded readings, duplicate evidence and author decisions remain in the bundled provenance audits. Missing facsimiles already investigated are recorded outcomes. Separate volume leaves, colophons, dedications and ownership marks are not silently combined with the selected title leaf.

Metadata names and complete author/editor profiles are literal labels, not fully disambiguated people. Printing places do not establish readership, teaching or circulation. `suspected_reprint_of` records retained candidate relationships directed from later to earlier publication years. For equal years, an author-confirmed direction is preserved; otherwise the item with fewer populated bibliographic fields points to the more complete one, with a stable item-ID tie-break. This convention does not establish within-year chronology or a verified textual genealogy. Original directions, exclusions and completeness scores remain in `scripts/inputs/reprint_relationship_resolution.json`. Optional short titles, formats and book coverage remain missing where they are not needed for the retained analysis.

## Rebuild and validate

Python 3.10 or newer is sufficient. This folder is the single current dataset; rebuilding needs no third-party libraries, original checkout, network service, manuscript or agent archive.

```sh
python3 scripts/build_dataset.py
python3 scripts/check_standalone.py
```

Run from this directory. The build recreates CSVs, schemas, the codebook and asset checksums from bundled inputs and reuses the permitted images. For a quick schema/evidence check alone, run `python3 scripts/validate_dataset.py`. The standalone check also runs the coverage and metadata audits. These audits write current coverage and metadata inventories to `validation/`; they do not classify records or authorize enrichment. `validation/standalone_rebuild.json` records the independent rebuild check. `SHA256SUMS` covers the current dataset files.

`zenodo-metadata.json` contains the prepared deposit metadata. This directory contains no upload ZIP or separate staged copy. Publication still requires the author's instruction.

## Release boundary and development history

This directory is the complete Zenodo package. The sibling `research/` directory holds analyses, release-change records, development archives and maintainer tools; none is a package rebuild dependency or part of the deposit. The manuscript is maintained in a separate repository.

The package is in wrap-up with its existing coverage frozen. Develop new analyses in `research/` first. Deliberately accepted results (including new categories or LLM semantic extraction), with necessary methods and provenance, become part of this package when required for Zenodo; record their manuscript impact. Do not expand coverage as an incidental cleanup. Verified factual errors require documented corrections and review of their consequences for dataset counts and manuscript claims.

The production readings and necessary correction records in `scripts/inputs/` are substantive dataset provenance and remain here. Some historical records retain original `review/...` attachment paths; those attachments are archived under `research/agent-work/dataset-preparation/review-archive/` in the research repository. Historical paths and frozen input hashes are preserved.

## Rights and citation

Research data, documentation and classifications are CC BY 4.0; code is MIT. Third-party source materials retain their recorded rights. Matching-copy permission is assessed per source-copy row. Only 25 permitted matching images are included; a catalogue link, public-domain original or another copy’s permission does not automatically clear an image. Other inspected images remain outside the deposit, with source links and hashes preserved. Transcription and image rights are separate.

Creator: **Joskowicz, Mia**. First release version: **v1.0.0**. See `CITATION.cff`. The Zenodo DOI can be added when the author publishes the deposit; no DOI is invented here.

Agent development history and manuscript wrap-up outputs are outside this folder. Catalogue-notification drafts remain in the agent archive and are unsent.

## Reading the classification dictionary

`data/classification_scheme.csv` records annotation provenance and coverage, without assigning analytical usage or currency. No category is labelled current, legacy or unused.

| Columns | Meaning |
|---|---|
| `annotation_performed` | Whether an assessment/span is recorded. `not_documented` does not prove it was never annotated. |
| `annotated_by`, `annotation_when` | Recoverable person/agent/process and dates; unknowns and snapshot-only dates are explicit. |
| `annotation_model`, `annotation_reasoning_effort` | Model/effort where recoverable or author-reported; mixed phases and unknowns remain explicit. |
| `annotation_prompt_status`, `annotation_prompt_reference` | Whether an exact task request was recovered, partly recovered or not recovered, and where it is preserved. |
| `annotation_provenance_reference` | Attribution evidence, source records and limitations. |
| `coverage_status` | `full`, `partial` or `unpopulated`, relative to the stated population and counting basis. |
| `coverage_items`, `coverage_total`, `coverage_scope`, `coverage_basis` | Coverage numerator, denominator, population and what was counted. |

General categories use the 775 active corpus items, excluding the fixed temporary holds. The nine Euclid-use categories use their fixed 52-item eligible population; catalogue inclusion basis uses active Elements; the eight-way historical categorization uses its retained active input subset. Thus the 23 `tp_` categories have partial active-corpus coverage (762/775), while each Euclid-use function has full coverage of its smaller scope (52/52). Neither fraction is a category-positive rate. Uncertain decisions count as assessments; unassessed placeholders do not.

For segment categories, coverage counts only items with exported spans. A missing span does not establish an assessed absence, nor do exported spans establish a complete original segmentation pass. Unpopulated means no assessment/span is recorded under that category in the distributed tables, not that no one ever considered it.

`annotations.csv` stores decisions, `segments.csv` stores literal passages, and `annotation_evidence.csv` links them. Annotation provenance is in `scripts/inputs/annotation_provenance_2026-11-23.json`; exact recovered user task requests are in `scripts/inputs/annotation_task_prompts_2026-11-23.json`. The recovered completion request covers only part of the 23-category review history; earlier pilot prompts/model identities are not recovered. The author supplied GPT-6.1 Sol / medium for identifiable Codex coding; that attribution is explicitly author-reported, not independently verified from run logs or projected onto earlier inputs. Task requests are preserved verbatim, without claiming recovery of all execution context or subsequent decisions.
