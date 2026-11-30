# Publication boundary audit — 30 November 2026

**Recommendation: retain the current dataset and its substantive provenance, and add a small article-analysis layer before making the publication repository. Dataset reconstruction passes; standalone reproduction of the article is incomplete.** Most missing materials are analytical exporters, results and methods, rather than missing semantic classifications. No dataset changes, removals, publication, repository creation or new semantic coding were performed.

The authoritative manuscript is `/Users/mia/dev/personal/2026-nov-title-pages-writing/main.tex`, read from the working tree on 30 November, SHA-256 `1ef8bde2993ce028b1ba12d2ad0ffdcde90c7ac48a01f8fc47b6f887d76bc9e7`. Its repository HEAD was `fda96eb6502fb9972a53c99610e6c33644fa9d85`. The title is **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**. Line references below refer to this exact source. Style/todo inputs do not contain additional quantitative analyses. Earlier manuscript fragments in the research archive were not treated as authoritative.

## Audit materials and scope

| File | Contents |
|---|---|
| [manuscript-reproducibility-inventory.csv](manuscript-reproducibility-inventory.csv) | 53 entries covering quantitative prose, every quantitative table and trend, the corpus chart, classification example, illustrative facsimiles and externally sourced historical numbers. Fields include category mappings, filters, denominators, software, outputs, publication gaps, scope IDs and positive IDs where applicable. |
| [dataset-file-inventory.csv](dataset-file-inventory.csv) | All 947 non-cache publication files, individual hashes, sizes, six-way primary classification, recommendation, content-read dependencies, checksum-read dependencies and possible textual references. |
| [research-file-inventory.csv](research-file-inventory.csv) | 1,214 pre-existing non-bytecode files, including OS metadata, archived evidence and local-only source material. Hash matches identify material already bundled in the dataset. The new audit directory itself is excluded. This is an exhaustive file inventory, not a claim to have re-reviewed every archived interpretation or source image. |
| [dependency-read-trace.csv](dependency-read-trace.csv) | Actual file reads and caller lines from successful isolated build, validation, metadata/coverage audits and credential-table generation. Distinguishes content reads from byte/hash verification. |
| [external-reference-inventory.csv](external-reference-inventory.csv) | 157 JSON string occurrences containing historical review/archive/local-context paths, with exact JSON pointers. Multiple occurrences can reference the same attachment. This is a bounded path-pattern screen, not an exhaustive link resolver. |
| [manuscript-media-inventory.csv](manuscript-media-inventory.csv) | Ten embedded image files: nine facsimile panels and the corpus plot; hashes and exact-byte matches against bundled images. Different encoding does not prove a source witness is absent. |
| [current-release-facts.json](current-release-facts.json) | Current membership, category counts, languages, illustration states, profile geography, reference-positive records and inclusive-French inventory. Missing scoped extension rows must not be interpreted as assessed negatives. |
| [temporal-audit.json](temporal-audit.json) | Actual obsolete-entry-point failure and unchanged-function verification of the seven manuscript models on current released annotations. |
| [credential-table-check.csv](credential-table-check.csv) | All 80 count cells in the manuscript language/credential table checked against current annotations; two presentation-rounding differences from Python's default formatting are explicit. |
| [verification.json](verification.json) | Isolated checks, including a fresh, unrebuilt release copy; versions and original-release non-cache fixity check. |
| [audit-scope.json](audit-scope.json) | Manuscript fingerprint and complete pre-audit non-cache dataset hashes. |
| [filesystem-hygiene.csv](filesystem-hygiene.csv) | Twelve bytecode/OS metadata files across both trees at inspection, outside the publication inventory. Exclude these from any export. |
| [README.proposed.md](README.proposed.md) | Proposed public README, for review only; not applied to the dataset. Future analysis commands are deliberately not presented as working commands yet. |

The live `research/scripts`, retained research inputs and analytical outputs were compared against the manuscript and release. Archived tools, inputs, evidence and superseded outputs were inventoried; exact duplicates and referenced attachments were traced. This audit does not validate the historical truth of every annotation or resolve unknown third-party redistribution rights.

## 1. Two different reproducibility boundaries

**Dataset reconstruction:** a fresh disposable copy of the current release passes `scripts/check_standalone.py` under Python 3.12.6, with 942 compared files and a byte-identical isolated rebuild. The copy needs no research tree, manuscript, network, API or LLM. Separate build, validator, semantic-coverage audit, metadata audit and credential-table runs also pass. The release has 11 CSV tables, 805 stored items, 792 distributed transcription files and 25 images. The 792 texts include inactive imported material; they are not 792 active accepted texts. Core review covers exactly 762 active items: 740 image-based and 22 author-verified EiP texts without local images.

**Article analysis:** `check_standalone.py` checks reconstruction and some credential outputs, not the full article's claims, tables, chart or statistical models. Most article-facing analytical scripts, methods and outputs remain outside the deposit. A release consumer cannot presently run one documented command to reproduce the article.

`python3 research/scripts/check_dataset_boundary.py` and its `--validate` variant stop on **pre-existing drift from the 23 November baseline**. That happens before `--validate` runs validation. It is not a failed dataset rebuild. The audit therefore ran the existing standalone checker in a fresh temporary copy directly. The baseline was not refreshed. `check_base_keys.py` passes its retained historical populations: 909 title pages, 843 representatives, 286 Elements representatives and 320 geography items, with three extra snapshot metadata keys explicitly excluded. Those checks establish historical input integrity, not current article membership.

## 2. Manuscript findings and what must be added

All current analyses must start from `annotations.category_id=in_comparison_1482_1705` and `value=yes`, then join `items.item_id`. This gives **762 active items: 272 Elements / 490 other mathematics**. The 30 temporary holds and 13 separate exclusions remain stored. Reprints remain distinct. A missing extension row outside its scope is not a negative classification.

### Corpus description and chronological figure

Manuscript lines 101, 165, 175–185 and 658 report the current population, illustration states, city/language coverage, formats and chronological concentration. `research/scripts/build_current_corpus_tables.py` is already updated to 762/272/490 and produces the needed CSVs, TeX and PNG/SVG under `research/results/current-corpus/`.

Its inputs are all already bundled: `items.csv`, `annotations.csv`, `item_places.csv`, `places.csv` and the fixed hold JSON. It counts normalized printing place IDs, splits multilingual labels for coverage, uses `year_start` with inclusive quarter-century intervals and keeps unknown format in the denominator. It needs the standard library plus Matplotlib. It does not depend on historical matrices. The missing items are this exporter, its methods/provenance and its article outputs.

Current coverage is 55/72/91 cities and 9/7/9 languages for Elements/other/union. The city union is not the sum of group totals. Two active other-mathematics items, `1496` and `bib-252`, have no printing place and remain in item denominators. Elements formats are octavo 113/272 = 41.5%, quarto 67/272 = 24.6%, folio 53/272 = 19.5%, with three unknowns. Illustration states are 30 yes, 214 no and 28 image unavailable over 272. The older illustration input contains 278-item historical totals; it should be retained and a current-membership summary generated from `title_pages.has_illustration`.

The embedded manuscript chart differs in styling and bytes from the Matplotlib output; its visible total labels agree: 7, 23, 35, 100, 73, 116, 182, 107, 94, 25. Their sum is 762. There is no demonstrated numerical chart discrepancy, but the final figure should be linked to the bundled CSV/code rather than a Google Sheets comment alone.

### Canonical identity, explicit book coverage and Euclid-use table

Lines 286–320 and 658 use `tp_euclid_named`, `tp_book_coverage_explicit` and the nine `euclid_use_` categories. The current released data support 241/272 naming Euclid, 181/272 explicit book coverage and 52/490 other-mathematics items naming Euclid. Do not substitute the optional metadata book-coverage field for the dedicated reviewed explicit-title category.

The Euclid-use table has nine overlapping counts: foundation 25, practical foundation 21, extraction/incorporation 19, interpretation 15, authority 7, accompanying work 7, reorganisation 6, methodological model 3 and correction/contestation 3. All categories, frozen readings, definitions and evidence are already in the deposit. `dataset/scripts/euclid_use.py` and `book_coverage.py` export/validate annotations; they do not produce the analytical table.

Reuse `research/scripts/build_euclid_use.py`'s table logic, replacing research input references with bundled inputs or released annotations. Its 52-item scope survives the membership change, but its generated prose still describes 775/497. `build_book_coverage.py` uses the original 278-entry review, frozen historical input hashes and an obsolete assertion, rather than a current summary. A small exporter of current released decisions is preferable to changing the frozen review.

**Denominator difference to document:** the manuscript table explicitly uses 52 for every percentage, including interpretation 15/52 = 28.8% and correction 3/52 = 5.8%. The research summary uses yes/(yes+no), giving 15/51 = 29.41% and 3/51 = 5.88%, because each has one uncertainty. These are different declared estimands, not incorrect manuscript arithmetic. Publish fixed-scope proportions and uncertainty counts; binary proportions can appear in separate columns.

### Editorial-interventions table and prose counts

The table at lines 322–332 uses these exact category mappings:

| Manuscript row | Released category | Yes | Uncertain |
|---|---|---:|---:|
| Selection/extraction | `tp_selection` | 124 | 2 |
| Addition/supplementation | `tp_addition` | 118 | 1 |
| Translation | `tp_translation` | 106 | 4 |
| Commentary/explanation | `tp_commentary_explanation` | 97 | 2 |
| Demonstrations/proofs | `tp_demonstration` | 82 | 1 |
| Correction/revision | `tp_correction` | 81 | 1 |
| Brevity | `tp_brevity` | 55 | 0 |
| Restoration | `tp_restoration_claim` | 22 | 0 |
| Philological method | `tp_philological_method` | 12 | 2 |
| Symbolic/algebraic method | `tp_symbolic_method` | 11 | 0 |

The caption uses all 272 assessed pages, including uncertain decisions, for descriptive percentages. It is not the binary denominator used for regression. The all-item columns of `research/results/jesuit-editorial-practices/comparison.csv` already reproduce these counts. Reuse that count loop from `build_jesuit_editorial_table.py`, not its Jesuit-only subset table or obsolete 775/278 population gates. No dedicated article-wide editorial exporter exists in the deposit. Lines 596–598 additionally use `tp_ease=82`, `tp_general_benefit=75` and `tp_practical_application=34`; include them in the same claim-summary output.

### Adapter-profile printing geography

Lines 335–386 and 661 use complete literal **joint profiles**, not pooled person identities. The current deposit already has the fixed regional map, author overrides, profile IDs/labels, classifications and a suitable analytical implementation: `dataset/scripts/adapter_geography.py::calculate()`.

Reusing that function on current data gives precisely the manuscript table:

| Extent | Profiles / 115 | Items / 272 |
|---|---:|---:|
| One city | 85 | 138 |
| Several cities, one region | 15 | 56 |
| Two regions | 14 | 65 |
| Three or more regions | 1 | 13 |

Thus 15/115 profiles and 78/272 items are cross-regional. This is not a count of readers, actual circulation or independent textual families. Regions are fixed analytical groups, not modern states or dated sovereignty. Current active Elements all have known printing places; the original unassessed profile involving `s.l_1650` is historical after the exclusion, with no place inferred for it.

The research wrapper and retained outputs still assert/show 120 profiles / 278 items and compare the authored historical review. Do not promote that wrapper unchanged. Add the small presentation layer around the existing dataset calculation. `adapter_person_geography.py` and its pooled person outputs answer a different question and must not be substituted. They remain useful published supplementary functionality already accepted by the author.

The separate French claim uses **inclusive French language membership**: 52 including four French-Latin items, whereas the credential table has 48 French-only items. The six foreign-imprint items are `Amsterdam_1697`, `Amsterdam_1700`, `Geneva_1611`, `Geneva_1628`, `Lausanne_1683`, `The_Hague_1690`. Add this explicit query to the claim summary; do not silently switch language grouping conventions.

### Clavius and Commandino

Line 341 uses the broad `has_clavius_reference` (13 positives, six cities) and `has_commandino_reference` (nine positives, five cities; latest 1702). All corresponding data, schemes, literal evidence and person relationships are already bundled. The six stronger `tp_clavius_source_following` positives are a distinct measure.

The research positive inventories and summaries are missing from the deposit. Reuse their export logic on current released annotations rather than rerunning the research wrappers against the original 278-entry reviews. Broad references include own editions and an accompanying-work reference: `London_1661` names Commandino for the Divisions, not a claim that its Elements follows Commandino. This qualification is needed when interpreting the counts.

### Institutional affiliations and credentials by language

Lines 431–558 report 137 credential-positive Elements pages, including 62 academic and 63 religious positives, and the combined language-by-type table. `dataset/scripts/credential_tables.py` already reproduces two useful tables from released data. **Neither is the exact manuscript table.** Its type table uses 137/175/312 credential-positive denominators. The manuscript uses all credential-presence-assessed pages within each exclusive language group, including the credential-negative pages.

Reuse the existing language normalization and count logic plus `research/scripts/build_credential_heatmap.py`'s type cross-tab. Generate the manuscript's combined table with row denominators 144 Latin, 48 French, 18 Dutch, 15 Greek-Latin, 13 English, 11 Italian, 8 German, 7 Spanish and 8 Other. Greek-Latin must normalize both `Latin, Greek` and `Greek, Latin`. Other combines Arabic-Latin, French-Latin, German-Latin and Greek. It has two credential-positive items. Types overlap and uncertainty stays in denominators but not positive numerators. The Dutch civic 11/18, Spanish military 3/7 and Spanish any-credential 7/7 follow these rules.

The heatmap wrapper is not currently runnable unchanged: it asserts 775/278 and describes six unassessed Elements pages. The manuscript uses an embedded TeX heat table, so reproducing its numerical cells/colour scale is required; publishing the unused PNG heatmap is optional. Existing classifications include source authors and accompanying-work contributors, not just principal adapters. Table/prose should avoid narrowing that operational definition inadvertently.

All 80 count cells, including the total row, agree with current annotations. Two manuscript percentages use conventional half-up rounding while the research heatmap's Python formatting uses ties-to-even: Latin religious 45/144 is displayed as 31.3% rather than 31.2%, and French court 3/48 as 6.3% rather than 6.2%. The underlying counts agree. Declare the presentation rounding policy and implement it explicitly if reproducing the manuscript exactly; do not treat this as a classification discrepancy.

### Jesuit affiliation

Lines 560–565 and 661 use `tp_jesuit_affiliation`, not the historical `jesuit_marked` union or an identity census. Current Elements results are 56/272 = 20.6%; first positive `Rome_1574`; 3/60 in 1550–1599, 18/81 in 1600–1649, 35/101 in 1650–1705. Late Latin-only and French-only results are 22/43 and 7/21. Dutch/German absence is absence of explicit marking, not absence of Jesuit participation.

`analyze_current_jesuit_affiliation.py` produces the required descriptive tables, but asserts 775/278, reads a research regional scheme and also performs a much wider exploratory scan. Reuse only article-needed tabulations and the already bundled regional map for Elements. The 419 Fisher/BH exploratory cells, matched-language test, Jesuit editorial contrasts and additional omission cases are not reported statistical findings in this manuscript; they need not be promoted merely because they exist. A brief case crosswalk suffices for the Lausanne 1683 / Amsterdam 1700 comparison.

### Greek-source translation, ancient authority and explanatory role

Line 577's **eight** from-Greek translation claims cannot be regenerated from `tp_translation` alone. `count_greek_translation_claims.py` preserves an indispensable scoped distinction: eight strict Elements-target claims versus five additional from-Greek claims about Optics/Catoptrics/Phaenomena within the frozen metadata Elements population. The eight IDs are `Ansbach_1610`, `Basel_1562`, `Lyon_1645`, `Lyon_1646`, `Oxford_1705`, `Paris_1622`, `Paris_1632a`, `Rome_1545a`. No dedicated released source-language category encodes this complete target distinction. Promote the accepted frozen claim-target inventory and methods from `research/results/greek-translation-claims/`, plus an adapted exporter. Do not replace this with a new semantic or keyword classification. Preserve the existing bibliographic categories.

The ancient-authority 55 positives, early 12/30 = 40.0% and late 8/100 = 8.0% are reproducible from the bundled `tp_ancient_scholar_authority` decisions. Its full-text screening versus contextual readings, four reused visual warrants, exact evidence and uncertainty are already bundled. Original 775-entry reviews remain methodological provenance; the builder projects onto current membership.

Line 596's 78 explanatory-role positives are available under `tp_adapter_explanatory_role`, distinct from the 97 generic commentary positives. Current counts are 78 yes, 184 no and ten uncertain over 272. Only 69 positives target Elements directly; nine concern other material on the selected leaves. The category includes expressly credited early-modern source adapters and does not imply a new contribution by the principal translator. Add a current summary and retain these qualifications, rather than promoting the historical research `release_module.py` alongside the equivalent bundled module.

## 3. Explicit statistical investigation

The existing `analyze_editorial_priorities.py` entry point was invoked with a temporary output path. It fails at `assert len(active)==775` with the current 762 active items. If bypassed unchanged, it overlays released ancient-authority values from `research/data/ancient-authority/review.json`. Both problems must be removed in a publication wrapper. The deposited review and annotations already supply the required decisions; a research runtime dependency is unnecessary.

There are **two distinct correction families** in the retained outputs:

1. `editorial-priorities/exploratory_trends.csv`: eight indicators in each of two corpora; 15 estimable tests after the all-negative other-mathematics philological outcome is excluded. Includes historical novelty. BH is over those 15 tests.
2. `editorial-priorities/seven-indicators/trend_tests.csv`: seven reviewed Elements indicators only, BH over seven. This is the source of the manuscript footnote's 0.008, 0.035, 0.035 and 0.243. Its wrapper imports `fit()` from the first script, asserts 278 Elements, and checks against a research output file. It is also not a standalone publication entry point.

The audit reused **the unchanged existing `fit()`**, selected current released binary annotations and reproduced all seven raw p-values and seven-test q-values exactly. The removed items were unassessed and had not entered these fits. This establishes that those reported model results survive the corpus revision; it does not make the obsolete commands runnable. The model comparison is in `temporal-audit.json`.

| Reviewed Elements indicator | Binary N | Yes | OR / century | Clustered p | BH q, seven tests |
|---|---:|---:|---:|---:|---:|
| Restoration | 272 | 22 | 0.5075 | 0.208192 | 0.242891 |
| Philological method | 270 | 12 | 0.1559 | 0.014858 | 0.034669 |
| Clarity/ease | 272 | 82 | 1.9916 | 0.126527 | 0.177138 |
| Brevity | 272 | 55 | 2.8260 | 0.012687 | 0.034669 |
| Commentary/explanation | 270 | 97 | 0.4630 | 0.080713 | 0.141248 |
| Practical application | 268 | 34 | 0.5370 | 0.362703 | 0.362703 |
| Ancient scholarly authority | 268 | 55 | 0.2298 | 0.001109 | 0.007764 |

Required public method: binary logistic regression with intercept and `(year_start−1600)/100`, actual publication year rather than four aggregate period observations; SciPy BFGS with analytic score and convergence check; inverse observed information; cluster-summed score sandwich; finite-cluster factor `G/(G−1) × (N−1)/(N−2)`; two-sided normal Wald tests and exponentiated confidence bounds. Cluster key is the sorted set of **adapter person IDs joined into a complete joint profile**, or an item singleton if no adapter. Do not confuse that model key with pooled individual-adapter geography, suspected-reprint links or the descriptive profile IDs. Category-specific N and cluster counts (113–115) must be exported. No language/place/format adjustment or causal inference is claimed.

The original requirements omit **SciPy**, despite direct imports by these analyses. Minimal article-analysis dependencies are NumPy, SciPy and Matplotlib; pandas, seaborn, scikit-learn and Markdown are not necessary just because the historical report uses them. Preserve tested versions or a tested lock/constraints file. The diagnostic model check used the available Python 3.9.18 / NumPy / SciPy environment recorded in `verification.json`; the dataset's supported Python 3.10+ workflow was checked separately with Python 3.12.6. A final promoted analysis environment still needs a clean supported-version test.

**Novelty needs explicit manuscript qualification.** The abstract and conclusion describe increasingly frequent novelty formulations. The only current supporting quantitative measure is historical `claim_novelty_modernity_invention`: 24 yes among 243 binary Elements records, with OR 6.5865 and clustered p 0.0002006 in the wider scan. It is not a source-reviewed census of innovation, and its fields/representative history differ from the core semantic categories. Recomputing that Elements fit on released annotations gives the same fit. If retaining the wider-scan adjusted result, bundle all 15 estimable models and the correction family; do not attach the seven-test q-values to novelty or silently turn the seven-test family into eight. The author can instead narrow the prose to its explicitly historical operational measure or remove the inferential novelty assertion. No new innovation coding is proposed.

## 4. Manuscript/result discrepancies and qualifications

| Finding | Consequence / recommended action |
|---|---|
| Current article totals versus old analysis headers and assertions | Current article membership is supported. Update analytical entry points and current outputs; preserve dated reviews unchanged. Do not report 775/278 as current. |
| Manuscript p-values versus parent METHODS summary | The manuscript matches seven-test BH, not the earlier 15-test family (restoration q .243 versus .284; philology/brevity .035 versus .037). Bundle the correct subdirectory and explain both families if retaining novelty. |
| “Full statistical procedure and results are documented in the accompanying dataset” (line 583) | Presently false as a packaging statement: fitter, methods and results are outside `dataset/`. Publication blocker until promoted. |
| “Scripts used in the study” (lines 167, 196) | Currently the deposit mainly contains dataset-building/classification software, not most article analyses. Add the analysis layer or narrow the statement. |
| Novelty language (abstract/conclusion) | Qualify as a historical keyword measure; do not imply a newly reviewed semantic innovation category. |
| Euclid-use interpretation and correction percentages | Fixed 52-item manuscript percentages are valid but differ from binary research rates. Publish uncertainty and both denominator definitions. |
| Credential and Jesuit wording about “adapters” | Operational measures can include credited source authors/accompanying-work contributors and interlocutors. Clarify scope; do not silently reinterpret them as principal-adapter-only counts. |
| Explanatory-role 78 | Count supported, but 69 target Elements directly. Preserve mixed-target and source-contributor qualification. |
| “Eight” Greek translations | Supported only with the strict target-specific inventory; generic translation annotation yields neither the target distinction nor the strict count. |
| French 52 versus French credential row 48 | Inclusive language token versus exclusive monolingual group; both supported and must be documented. |
| Core table percentages versus temporal rates | All 272 assessed versus category-specific yes+no; do not use a single global denominator for both. |
| Credential table rounding | Counts agree in all 80 cells. Two .05 ties differ from Python's default one-decimal formatting; document half-up presentation rounding or align the displayed cells deliberately. |
| Methodology says manual transcription review/human oversight | Preserve the distinction between accepted full texts, agent item readings, author sampling/corrections and individually author-verified decisions. The deposit does not establish independent human double coding or complete original LLM execution recovery. |
| Item/distinct-edition prose (line 188) | Align wording with the evidence-based duplicate policy and explicit exclusions. Do not substitute a new deduplication algorithm based only on title/format differences. |
| Chart image styling/bytes | Visible series totals agree; archive/generated-data provenance still needs to accompany the final numerical figure. |

No verified factual correction to a bibliographic record was established or applied. These are packaging, reproducibility and interpretation findings; manuscript files were left unchanged. Nonsignificant trends should remain “not statistically supported,” not evidence of absence of change.

## 5. What belongs in the deposit, and dependency-aware removal candidates

The inventory assigns a primary class per file; roles overlap. Class 1 is published research data (828 files: 11 tables and 817 source files); class 2 necessary reconstruction/validation content (47); class 3 provenance/documentation/fixity (47); class 4 software/results (23); class 5 optional historical supplements (two). Class 6 bytecode/OS files are enumerated separately. Class 2 is operational, not a claim that every consumed field is substantively indispensable. No whole substantive input is recommended for immediate deletion.

### Retain published data and frozen annotation inputs

Keep all 805 records, all 43 inactive records and the two fixed exclusion decisions. Their presence is intentional, not accidental scope expansion. Keep accepted core and extension readings, scheme versions, literal evidence, annotation prompts, recoverable model attribution, author corrections, source-witness hashes, bibliographic merges and counting policy. A regenerated CSV is not enough to explain these decisions. `review_status=reviewed` in an export must not be described as individual author verification when it means agent review.

Keep `research_inputs.json`, curation, corrections, source comparison/evidence, approved scheme, semantic review, item/catalogue inclusion reviews, USTC verification and the required extension inputs/modules. Runtime tracing establishes genuine structured-content dependencies, including `research_assistant_findings.json` used by the validator for catalogue evidence. “Research assistant” in a filename is not grounds for removal. `catalogue_metadata_snapshot.json` is a validator dependency and supports metadata provenance; it is not redundant with current `items.csv`.

Keep historical rules and representative features while their classifications remain distributed. The validator replays **30,856** historical predicates and the original 78-case heuristic. `historical_rules.py`, `recovered/rules.json`, `representative_features.json`, `euclid_reference_cases.csv` and `euclid_reference_types.json` have substantive dependencies. The historical novelty measure is also used in the article. Removing the entire recovered directory would break both reconstruction and methodological traceability.

### Distinguish checksums from substantive dependencies

The builder hashes every `scripts/inputs/` file into `datapackage.json` assets; the validator verifies those bytes. Thus every input is read even when no analytical/build logic consumes its content. `dependency-read-trace.csv` distinguishes those hash reads from structured content reads. **A checksum dependency requires deliberate manifest regeneration after an approved removal, but is not by itself a scientific reason to publish an incidental note.** Conversely, absence of a structured read does not establish dispensability: referenced author decisions and superseded readings remain substantive provenance.

| Candidate | Class / recommendation | Dependency and required treatment before any approved removal |
|---|---|---|
| Bytecode caches and `.DS_Store` | 6; exclude from repository/deposit export | Neither is part of the release checksum model. Use explicit export exclusions. Listed separately; no substantive data affected. |
| `scripts/inputs/recovered/named_reference_citations.json` | 5; candidate for research-only historical supplement | Traced only for byte/hash verification; no other filename reference found beyond `datapackage.json`. Current broad Clavius/Commandino measures come from their reviewed extensions. Confirm no external prose citations require this old list, retain its origin where necessary, then regenerate assets/manifest and test isolated rebuild. Author approval before removal. |
| `scripts/inputs/recovered/historical_context.json` | 5; split or relocate old report summaries, retaining useful operational definitions | Only hash reads observed; no filename reference beyond manifest. Contains old 557/78-item summaries **and** definitions/context for the eight-way heuristic. Preserve definitions/provenance in a concise historical-method document before relocating incidental discussion. Do not remove the actual 78-case input or predicate replay resources. |
| `scripts/inputs/history/approved_classification_scheme_approved-1.json` | 3; retain by default | Checksum-only runtime reads, but `method_activation.json` references the superseded scheme. Earlier definitions explain methodological change. Relocation requires a stable replacement provenance link, not deletion of the old scheme because it is historical. |
| `source_screen.json`, `source_search.json`, `source_queue_followup.json` | 3; keep outcomes/evidence; consider extracting incidental search chatter only | Checksum-only reads in traced execution; source comparison, semantic witnesses and documentation refer to search outcomes. `source_search.json` includes 61 screened historical path occurrences, mainly web leads. Before any field pruning, retain failed/unavailable-source outcomes, accepted witness identity, hashes and decisions, resolve references and regenerate hashes. No whole-file deletion recommended. |
| `research_assistant_completion_2026-11-22.json` | 3; keep substantive decisions; draft-path field is incidental | Contains one unsent catalogue-notification draft path alongside witness/catalogue decisions. Removing the entire file would discard provenance. Consider relocating only the incidental draft-path/context with author approval; the draft itself already stays outside the deposit. |
| `method_completion_2026-11-21.json`, `method_activation.json`, `parallel_review_integration_2026-11-22.json`, `review_consistency_2026-11-22.json`, `semantic_witness_alignment_2026-11-22.json`, `symbolic_language_scope_2026-11-22.json` | 3; retain or reorganize, not disposable development history | Current semantic reviews/author decisions and earlier versions refer to them; explanations of changed rules, text repairs and witness consistency matter even without runtime parsing. Consolidation must preserve superseded values, evidence and decision attribution and repair every provenance pointer/hash. |
| Dated merge/duplicate/author-decision files | 3; retain | Many are checksum-only at runtime, but explain changes already folded into curation, merge mappings and current readings. Do not equate a superseded population embedded in a correction record with an active inclusion rule. Preserve corrections, author instructions and before/after values. |
| `recovered/replay_audit.json`, `segmentation_audit.json`, `reprint_relationship_resolution.json` | 3; retain as generated methodological audits | Builder regenerates them; the relationship audit is also parsed by validation. Their contents explain representative/own-item disagreement, omitted ambiguous spans and relationship orientation. They are not expendable simply because generated. |
| `validation/metadata_audit.json`, `semantic_coverage.json`, `standalone_rebuild.json` | 3; keep one final current set | Checks write these; `check_standalone.py` excludes validation and `SHA256SUMS` from its byte-identical comparison and refreshes them afterwards. Removing them requires documentation/manifest changes; do not describe them as manuscript-result verification. No need to keep every earlier run. |
| README / CODEBOOK / changelog repeated histories | 3; move prose, keep limitations | README can be shortened. Generated CODEBOOK comes from `build_dataset.py`; editing only the generated file breaks reconstruction equivalence. Keep field definitions and limits in CODEBOOK, chronology in CHANGELOG/provenance. Update generator with any accepted documentation change. |
| Frozen review and historical population copies across JSONs | 2/3; not automatically redundant | Historical scopes/hashes support the unchanged-original-review plus current-projection design. Many modules validate historical review consistency. Deduplication requires a reviewed migration of references and schema; it is optional and offers little publication benefit. |

These are recommendations, not author approval for deletion. Most deposit size is source media, tables, texts and substantive readings; the two clearest optional historical JSON candidates are small. Aggressive deletion of annotation/correction records would lose more scholarly value than it saves. Preserve all author-accepted supplementary categories, including per-person geography, even if absent from this article, unless the author separately approves a scope change.

### External attachment references and rights

Historical `review/...` paths resolve in the research archive, not in a standalone dataset checkout. They include image attachments, EiP review batches, resolved questions and search leads. Some are local-only and Git-ignored even in research, so linking the research GitHub repository alone would not make all bytes accessible. None was required as a runtime file by the isolated rebuild. That establishes computational independence, not full independent reinspection of every source witness.

Create a concise provenance reference index distinguishing: (a) bundled literal text/decision with sufficient context, (b) public source URL/leaf/hash whose bytes are not redistributed, (c) historical local attachment retained only as an origin label, (d) a unique substantive author resolution whose wording should be extracted into a public decision record. In particular inspect `semantic_review.json`'s resolved question pointers for `Venice_1509`, `bib-12`, `bib-137`, `bib-162`, `bib-276`, `bib-68`; preserve any indispensable reasoning without importing entire chat batches. Do not erase existing paths/hashes or claim they resolve locally. Do not copy all `research/agent-work/` to repair historical links.

Copy-specific image rights are already bounded: only 25 images are bundled. The selected-page table records 30 permitted and 775 unclear image statuses over all 805 records; permission metadata is not identical to actual available/bundled image bytes. Third-party NoC-NC, ProQuest/EEBO and unclear representations should remain excluded unless specifically cleared. The manuscript's nine facsimile panels are not all identical to bundled files; e.g. Scarburgh matches `F2WVY3.jpg`, while Paris 1536, Strasbourg 1564 and Brussels 1689 have bundled alternate filenames/encodings. Antwerp 1645 is explicitly NoC-NC. Reproduction of the analytical chart must not require those illustrative facsimile bytes.

**A remaining rights-documentation issue concerns text, not just images:** 798/805 selected-page rows have `transcription_rights_statement=unknown`; seven record a newly made visual transcription contribution. That does not establish that all 798 are uncleared infringements or that all are active, but it prevents claiming every imported transcription has positively documented redistribution permission. The frozen JSON inputs also contain imported transcriptions, catalogue records and possibly overlapping third-party content; omitting a public text file alone would not resolve rights for its duplicated input text. Before deposit, make a bounded author review of the existing provenance/licensing basis for the imported texts (especially catalogue-derived EiP texts) and snapshots. Do not relicense third-party material by blanket assertion, fetch new sources, delete substantive texts or alter corpus membership as a cleanup shortcut.

## 6. Minimal publication structure and workflow

Preserve current paths initially; avoid a large reconstruction-input migration immediately before release. Add only the missing analytical layer and concise documentation:

```text
dataset/
  README.md                 # final release entry point
  CITATION.cff, LICENSE.md, LICENSES/, CHANGELOG.md
  datapackage.json, CODEBOOK.md, SHA256SUMS
  data/                     # unchanged 11 released tables
  sources/                  # transcriptions and permitted media, rights explicit
  scripts/                  # existing stdlib reconstruction/validation/modules
    inputs/                 # required frozen readings, decisions, provenance
  analysis/
    README.md               # one command, expected outputs, two levels
    METHODS.md              # categories, exact scopes/rates/models/limits
    requirements.txt        # only NumPy, SciPy, Matplotlib, tested versions
    reproduce.py            # all article outputs; configurable output directory
    check_results.py        # claims/cells/model tolerances against reference
    corpus_tables.py        # adapt current corpus exporter
    descriptive_tables.py   # reuse existing category/Euclid/credential loops
    geography.py            # call existing adapter_geography.calculate()
    temporal.py             # reuse existing fit(); explicit testing families
    inputs/
      greek_source_claims.csv # accepted existing 8/5 target inventory, no new coding
      manuscript_claims.csv   # exact article claim/category/output mapping
  results/
    credentials/            # existing useful conditional summaries
    article/                # current CSVs, TeX fragments, chart PNG/SVG, models
      input_manifest.json   # released input/code hashes and environment
      claim_check.json
  provenance/
    METHODS.md              # annotation process, limits, decision index
    REFERENCES.csv          # bundled/public/historical-only reference status
  validation/               # one final schema/coverage/rebuild record set
```

Names are a proposal, not implemented files. `analysis/reproduce.py --output DIR` should read published `data/` plus accepted bundled fixed method inputs, import existing release functions, never write classifications/transcriptions and never require `research/`. Code importing modules must use a package-relative path, not a sibling research checkout. Keep dataset reconstruction standard-library-only; analysis dependencies are separate.

Recommended workflow after implementation:

1. Run existing `scripts/check_standalone.py` in a disposable release copy to validate and reconstruct from frozen inputs. Document that it refreshes validation records/manifests.
2. Run `analysis/reproduce.py --output <temporary-output>` to regenerate the article's descriptive counts, five tables (including the evidence example), chronological chart and statistical outputs. Facsimile panels are source illustrations with a rights/source index, not computationally regenerated images.
3. Run `analysis/check_results.py` against the reference outputs and claim inventory: exact membership and counts; percentages rounded under declared denominators; numerical tolerances for fitted coefficients, covariance, p and q; explicit uncertainty; no unexpected missing categories; unchanged input hashes.
4. Test from a copy containing **only `dataset/`**, with network unavailable and no manuscript/research tree. No API credentials, original archives or LLM inference should be involved. Plot rendering may vary in metadata/fonts; verify numeric series separately rather than asserting cross-platform byte-identical PNGs.

Publish all seven reviewed-model rows, confidence intervals and cluster counts. If novelty remains inferential, also retain the wider model family in a clearly separated supplementary result; do not promote all the unrelated exploratory report. Preserve existing fit rather than switching libraries, models, cluster definitions or multiplicity rules during packaging.

Reproducibility here starts from **frozen human/agent annotation decisions and published metadata**. It reproduces exports, validation and quantitative analyses. The complete original LLM execution context, all pilot prompts/model versions, images available to every run and full conversational state were not preserved. Exact recovered task requests and author-reported model attribution remain valuable provenance, but they do not establish end-to-end regeneration of the original semantic annotation process. No original LLM services should be required or claimed reproducible.

## 7. Documentation changes for author review

Use the proposed README as a short front door. Move detailed chronological duplicate resolutions, retired population numbers, extension-promotion narratives and internal wrap-up instructions into CHANGELOG or provenance. Keep active/stored counts, membership selectors, overlapping categories, uncertainty, corpus selection limitations, contributor scope, review attribution, unknown rights and the two reproducibility levels visible.

Add a small article-use mapping alongside the existing dictionary: which categories feed each article result; which are historical heuristics; which are useful supplements. The current dictionary intentionally does not assign analytical currency, so this can be an analysis manifest without changing classifications. Do not relabel all `claim_` values as source-reviewed or mark unused categories invalid.

Update `zenodo-metadata.json` after accepted changes: it currently says manuscript calculations are maintained separately in research, which would contradict the intended standalone analytical package; its prepared `publication_date` is 22 November, not an actual confirmed deposit date. Preserve CC BY/MIT split and third-party exceptions. Set the real deposit date/DOI only when publication occurs. Update README, CODEBOOK generator text and metadata together to prevent a rebuild restoring obsolete public prose.

## 8. Prioritised implementation plan

| Priority | Action | Completion criterion |
|---|---|---|
| **Blocker 1** | Add standalone article-analysis software/results and exact claim crosswalk, reusing current code | A dataset-only copy reproduces every quantitative result in the 53-entry inventory; no research, external API, LLM or manuscript runtime access. |
| **Blocker 2** | Repair obsolete analysis gates and distinguish current outputs from frozen historical reviews | 762/272/490 selected; no 775/278 assertions in current entry points; current geography115/272; dated reviews unchanged. |
| **Blocker 3** | Bundle seven-indicator methods, SciPy dependency and exact BH family; resolve novelty presentation | Seven manuscript q-values reproduce; novelty explicitly heuristic and its correction family preserved if reported; no silent methodological substitution. |
| **Blocker 4** | Author review of scope wording and remaining redistribution basis | Article text matches contributor/target scopes and frozen annotation status; existing unknown imported-text/media rights have a documented disposition without unauthorized data deletion. |
| **Blocker 5** | Final release integration/review and fixity | Required standalone and article checks pass in clean isolation; original dataset diff and manuscript effects recorded in `CHANGES.md`; author reviews the concrete package. Historical baseline is acknowledged only through the established release-control process, not silently reset. |
| High | Shorten README; add current methods, reference index and category-to-article mapping | Current/stored/historical, binary/full-scope rates, agent/author review and two reproducibility levels are unambiguous. |
| High | Resolve indispensable author-resolution references and separate optional attachments | Key reasoning is public where permitted; public source links/leaf/hash remain; historical-only paths accurately labelled. |
| Optional | Relocate two small historical recovered supplements after dependency review | No broken provenance pointers; definitions preserved; manifests regenerated; dataset reconstruction and analyses unchanged; author approval obtained. |
| Optional | Broader folder reorganisation/deduplication, pinned environment/container, extra presentation figures | Useful only if it improves reuse without reopening scope or changing accepted data. Do not delay publication to archive all working history. |

The recommended promotion is narrow: accepted article analyses, necessary frozen target inventory, final outputs and methods. Preserve the full current dataset scope, all 43 inactive records and substantive provenance. Leave historical report matrices, broad exploratory scans, intake/recovery utilities, full-book downloads, chat batches, unsent notifications and superseded packaging attempts in `research/`.
