# Framing Communities of Learning

Companion dataset for **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**.

**Status: incomplete. Version 0.7.0, updated 22 November 2026.** This development package has not been deposited in Zenodo. Data, documentation and research classifications use CC BY 4.0; scripts use MIT. Third-party image and transcription rights remain separate; see `LICENSE.md`.

## Scope

The package contains 839 bibliographic items, all dated within 1482–1705, with explicitly recorded research populations:

| Population | Items | Counting unit |
|---|---:|---|
| Comparison corpus, 1482–1705 | 805 | 257 Elements and 548 other mathematical representatives |
| Elements representatives, 1482–1705 | 257 | Period-restricted representatives with author-corrected categories |
| Elements print-geography corpus, 1482–1705 | 286 | Author-corrected, deduplicated subset of the frozen geography source population |

These populations overlap; their counts must not be added. The 839 retained records comprise 805 comparison representatives and 34 records outside that comparison: 32 additional records from the frozen geography-source population and two nonmathematical historical witnesses (Hardy-3 and Rome_1593) excluded from release analyses by author decision. Venice_1491, 4ZSED7 and D40ZCO are other mathematical books, not Elements. These decisions, superseded values and population effects are in `scripts/inputs/release_decisions_2026-11-22.json`. One of those additional items, Stevin's Rotterdam *La castrametation* (`1QQS64`), is now categorized as other mathematical book and excluded from Elements geography; it remains as a related-item witness for the Leiden item (`RH6KEE`). Both Stevin items were reclassified by the author. Borelli's `Rome_1679` remains Elements, with unknown book coverage. Out-of-period and undated items from the former unrestricted Elements population, and their exclusively related records and media, are excluded. Membership is encoded by `in_...` annotations. An item is a neutral research unit; the terminology does not resolve historical distinctions between editions, impressions, versions and reprints.

By author instruction, the slash-dated items `London_1680–81`, `Mainz_1611_1612` and `bib-248` are dated to 1680, 1611 and 1491 respectively. Both year fields use the selected year; source date strings are preserved in item notes. Printing-place identities normalize Firenze to Florence and Louvain to Leuven; `place_as_recorded` retains the original wording.

The bibliographic language of Carducci's `Alcala_1637` is corrected to Spanish by author instruction; the former Dutch/Latin metadata is documented in notes. These decisions are recorded separately from the frozen inputs.

## Catalogue inclusion and related items

The catalogue cited by the inclusion reason **included in 'Euclid in print' catalog** is Benjamin Wardhaugh, Philip Beeley and Yelda Nasifoglu, [*Euclid in print, 1482–1703. A catalogue of the editions of the Elements and other Euclidean works*](https://zenodo.org/records/4269490) (2020), DOI: 10.5281/zenodo.4269490.

That reason is assigned to 222 items explicitly tagged `origin_eip_csv` in the imported `elements-dh` corpus metadata. This is a documented provenance check, not a new item-by-item audit of the catalogue PDF. Absence of that tag does not prove absence from the catalogue; other inclusion reasons require separate evidence.

`reprint_of` contains 95 in-package related-item links after removing the two former reciprocal links between the merged Scarburgh records and the superseded link from the corrected Archimedes item `Paris_1565a`. The historical input had 98 links: 85 from the explicit field in `elements-dh`'s selected-studies metadata export, and 13 additional links from unambiguous two-member reprint clusters. Cluster-derived links identify their source cluster in item notes. Reciprocal and forward-date links are not treated as a chronological genealogy. Three further external-target references are preserved in notes and the source snapshot rather than used as broken foreign keys or reasons to expand the corpus.

The author approved merging `F2WVY3` into `Oxford_1705` on 21 November 2026 after inspection established the same Scarburgh publication and Wellcome title leaf (including the handwritten number 86895). `item_aliases.csv` preserves the former identifier; all source-copy rows retain their source IDs, and the previously permitted JPEG remains bundled unchanged. The two former reciprocal links are removed as self-links. At that stage comparison membership stayed 812/260/552 and Elements geography changed from 291 to 290; the later arithmetic merge below reduces comparison membership to 811. `scripts/inputs/item_merges.json` records the decision and expected populations. Historical snapshots retain both original records.

Two previously empty short titles, `Leiden_1607` and `Valencia_1673`, are supplied from inspected matching leaves in `scripts/inputs/metadata_corrections.json`, separately from author curation.

## Layers

| Layer | Resources |
|---|---|
| Historical evidence | Bibliographic metadata in `items.csv`; `title_pages.csv`; `title_page_sources.csv`; images and transcriptions in `sources/` |
| Researcher interpretation | `segments.csv`; `annotations.csv`; `classification_scheme.csv`; person/place identifications and relationships; historical regions |

`bibliographic_category` is a researcher categorization retained in `items.csv` for convenience. Source metadata and research interpretation remain distinguishable through the codebook, annotation methods and snapshot references. Bibliographic languages are recorded in `items.csv`; claims such as “translated from Greek” are separate textual segments and interpretations.

## Files

`data/` contains 15 CSV resources, including `item_aliases.csv` for author-approved duplicate merges. `datapackage.json` supplies field schemas, primary and foreign keys, row counts, checksums, asset checksums and completion status. `CODEBOOK.md` defines every column and the counting rules. `classification_scheme.csv` defines the categories. Some resources have headers only because no verified records have yet been established for them; this is distinct from a negative research finding.

Each item has one title-page record. `title_page_sources.csv` preserves multiple source-copy references, access links and rights statements without treating them as additional items. Only a matching image with recorded redistribution permission is included. Image files keep their original format and are copied without modification. The existence of a file does not establish researcher examination. Copy-specific visual readings and author decisions are recorded in `scripts/inputs/source_evidence.json`; source-comparison outcomes are recorded separately from physical-copy provenance. Visual agreement does not reconstruct the original copy used for an imported transcription. `title_page_status` distinguishes established printed pages, the author-approved handwritten substitute, an absent title page, and unverified cases.

## Title-page evidence assessment

Seven missing title transcriptions were recovered by visual reading: `Venice_1491`, `4ZSED7`, `MM0YD0`, `Venice_1647`, `2BRI1Z`, `bib-90` and `WNYVAP`. Their methods and source qualifications are explicit. Newly supplied public-domain images are credited to Boston Public Library, Universitätsbibliothek Heidelberg and ETH-Bibliothek Zürich. The Boston mathematical section is catalogued as 1492; its undated title leaf is retained under the author's 1491 item date, with the discrepancy documented.

`s.l_1650` has no title page; the available `Venice_1482` leaf is the opening of Book I rather than a separate title page. Both remain bibliographic records and are excluded from title-page analysis by author decision. The author now confirms no title page for `70Q8M8`, `OT231L` and `bib-174`; this supersedes the earlier handwritten-substitute decision. All five absent records remain bibliographic-only.

All 839 retained items now have an explicit `source_comparison_status`:

| Outcome | Items | Meaning |
|---|---:|---|
| matched | 712 | Visual title/work and available-imprint agreement |
| corrected | 58 | Documented source-based corrections to imported text |
| conflicting | 0 | Unresolved work, printing, volume, page or text mismatch |
| no_local_image | 55 | Imported text retained as explicitly unverified |
| missing_transcription | 9 | No usable text, nine unavailable matching title-page witnesses |
| absent | 5 | Bibliographic-only records described above |

This is an identity and substantive-text comparison, not exhaustive diplomatic proofreading or proof of the original physical-copy provenance. The item-specific audit, image filenames and SHA-256 hashes, corrections and limitations are in `scripts/inputs/source_comparison.json`. Seven previously recovered visual readings retain their more detailed witness records in `source_evidence.json`. The initial OCR screen in `source_screen.json` is provenance for triage, not validation.

The package distributes 825 usable transcriptions and 25 matching images with recorded redistribution permission. Conflicting, missing-text and absent-title-page records have no distributed transcription, segments or title-page semantic classifications. Original imports remain in the frozen snapshot, so exclusions are reviewable. Of the initial 60 no-local-image texts, five now have accepted remote witnesses and 55 remain unverified; retaining them does not assert that their source-copy identity is established. Correcting a transcription does not validate the historical classifications attached to its surviving passages.

The review detected a systematic mismatch between numbered `ustc-` item keys and local image filenames. Visually supported associations are documented, but a reassignment does not transfer another source row’s permissions. Images without a confirmed matching copy/rights association are not bundled. Multivolume transcriptions corrected in this pass are restricted to the inspected general or specified volume title; unseen additional volume titles are not combined with it. Missing or withheld text does not establish that a historical title page never existed.

Historical extraction strings joined by ` | ` are split. Only uniquely located literal transcription spans are published as segments, with exact character offsets. Ambiguous and unmatched extractions are retained as provenance in `scripts/inputs/segmentation_audit.json`; they are not treated as continuous text or supporting passages. Historical category assignments remain unverified interpretations; new `tp_` assignments identify documented readings under the approved scheme. Illustration coding excludes printer's devices, small ornaments, basic frames and bleed-through; scenes, portraits and mathematical diagrams qualify. Values remain unknown except for individually examined pages.

The assistant intake corrects the date of `MorisS-21-9` to 1639, `bib-102` to 1653, `bib-119` to 1634, `bib-13` to 1575 and `bib-198` to 1673. `Cologne_1612` is freshly read as 1612; its earlier 1611 review was a reading error. `MorisS-25-8` retains item date 1659 / printed date 1658, and `bib-179` retains item date 1641 / engraved date 1628, by the accepted assistant assessment. `bib-119` now uses USTC 1007141 and Dutch; `bib-13` uses the requested USTC 23464 metadata. Live catalogue excerpts support those identities; USTC 3091676 is confirmed as the 1673 Wingate printing and retained.

The selected `Rome_1593` page is Possevino’s *Iudicium*, Lyon, Buisson, 1593; its stable key is retained while the former Rome/*Bibliotheca selecta* metadata, format and book coverage are superseded. `Paris_1565a` is Archimedes’ *Premier livre des choses egallement pesantes*, rather than the former Elements short title/hydrostatics text. Both are removed from Elements-only scopes. `Rome_1593` remains in comparison pending a separate mathematical-corpus boundary decision. `1496` uses the explicitly requested printed contents-title block. `bib-247` uses the supplied printed prefatory verse as its selected opening-title witness; the leaf has no bibliographic title or imprint, and the subsequent BEIC reading resolves the former `[ol?]` as **di** and corrects the second line to **el primo grado** (file `FL8024737`). Imported features and classifications tied to the superseded works/pages of `Rome_1593`, `Paris_1565a`, `GDIHEX` and `bib-247` remain withheld; fresh own-leaf `tp_` reviews now supply separate classifications. Unavailable images for `8DP4C1`, `Cambridge_1665` and `bib-1` do not establish that these books lacked title pages.

The dataset-agent follow-up resolved three of its four source conflicts: `EW54CX` now uses the photographed 1599 geometry/perspective title, `Leiden_1615` is confirmed against an independent Iacobus Marcus copy, and `London_1661` is confirmed against the matching Tomlins copy rather than Sawbridge. Each has a fresh 23-category semantic review. The remaining `ustc-59` case was subsequently resolved by the author: its correct USTC ID is 6017044, and it duplicates `ustc-33`. It is merged under `ustc-33`; the existing transcription and full review remain unchanged. Earlier Daniel searches are superseded for this item and preserved as provenance, without asserting that the separate Daniel catalogue record is wrong. Copy URLs, catalogue excerpts, hashes, rejected alternatives and limitations are in `scripts/inputs/source_queue_followup.json`; images remain in development `review/`, without new release permissions.

The author deferred the broad item-metadata/inclusion sweep in order to proceed with classifications. Source identity remains an item-level requirement; the deferred catalogue boundaries and optional metadata gaps are not silently treated as completed work. Frozen populations remain unchanged.

## Completed assistant assignment, 22 November 2026

All 23 remaining assigned records have documented outcomes in `scripts/inputs/research_assistant_completion_2026-11-22.json`. Five supplied images are preserved unchanged in `review/research_assistant_2026-11-22/images/`, outside release media. New own-leaf transcriptions recover `DDUZGF`, `HFRLRC`, `VQDBOK`, `Frankfurt_1506` and `ustc-23`; date/identity resolutions release eight previously conflicting texts. These are source acceptance decisions, with no new semantic classifications.

`HFRLRC` is replaced under its stable key with Hondius 1622 / USTC 1011178, following explicit author clarification. `VQDBOK` is replaced with Mydorge, Rouen, Osmont, 1639 / USTC 6814183. `UOH868` is excluded, reducing items/comparison/other by one; Elements populations stay 259 representatives / 288 geography items. Metadata replacements are corroborated by retained live USTC extracts. Hondius’s catalogue place field says Rotterdam, while its imprint specifies The Hague publication and Rotterdam sales; The Hague is retained as printing/publication place and the full catalogue imprint is preserved in notes.

Use 1585 for `bib-253`, 1625 for `bib-269`, 1577 for `bib-50`, 1697 for `bib-99`, 1634 / USTC 6035078 for `ustc-15`, and 1610 for `ustc-8`. `bib-273` retains publication year 1685 and printed-leaf year 1684. For `ustc-26`, the selected first-volume, second-edition title is dated 1623; a possible 1627 second volume and earlier/reprint history remain uncertain and are not combined with this leaf. No publication span is invented.

No facsimile is available for `66HH5T`, `77RUJE`, `E7J0Y4`, `V3JZK3`, `ZNLALU` and `Vicenza_1491`. Together with the earlier `8DP4C1`, `Cambridge_1665` and `bib-1`, these are the nine missing-witness records. Missing facsimiles do not establish absent title pages. The supplied Frankfurt title has no printed date/imprint; handwritten annotations are excluded.

The Boulenger correction makes `ustc-15` and `ustc-34` a supported duplicate candidate: same USTC ID and physical title leaf. The author subsequently confirmed the duplicate: `ustc-34` is merged into canonical `ustc-15`, retaining the alias and both source-copy histories. This reduces retained/comparison/other by one to 840 / 808 / 549; Elements scopes remain unchanged. The audit is `scripts/inputs/boulenger_merge_2026-11-22.json`. The live USTC 6014616 record still says 1605. A date-review notification draft is in `review/research_assistant_2026-11-22/ustc-6014616-notification.txt`; it has **not been sent**. The inspected unusual numeral is retained as `M. DC V X.` and interpreted as 1610 following the author/assistant finding.

## Bounded source search and classification pilot

`scripts/inputs/source_search.json` records an initial search for each of the original 60 `no_local_image` records: up to two recorded access links, one exact-year/person Internet Archive search, and one general web query, with limited follow-up on promising copies. Attempts, access failures, useful leads, rejected printings and witness-specific rights are explicit. Empty searches do not prove absence. Discovery batches are retained in `review/web_search_leads.json`; returned catalogue wording is not visual verification.

Accepted exact title leaves: Dou, Leiden 1607; Ardüser, Zürich 1627; Billy, Reims 1637; Zaragoza, Valencia 1673, second edition; Scarburgh, Oxford 1705. Ardüser, Billy and Scarburgh imports were expanded from abbreviated catalogue descriptions. The fetched witness images are not redistributed. The earlier permitted Scarburgh JPEG is retained after the duplicate merge. The inspected Montdoré 1551 leaf is explicitly rejected as verification of `Paris_1552`. Copy/leaf identifiers, image hashes and qualifications are in `source_comparison.json`; captured metadata extracts are in `source_witness_metadata.json`.

On 21 November the author supplied the assistant’s findings for 28 of the original 37 conflicts: 24 selected leaves are accepted or corrected, three lack an available matching title-page image, and `ABSZLW` is excluded completely. Those earlier outstanding assignments are now completed by the 22 November intake above; unavailable witnesses are documented outcomes. Of the original 16 unavailable/placeholder texts, two were recovered from commit `675d6cd`; the later outcomes are recorded separately. The intake, superseded records, supplied-image hashes, catalogue excerpts and item outcomes are recorded in `scripts/inputs/research_assistant_findings.json`; the twelve supplied images are retained unchanged under `review/research_assistant_2026-11-21/images/`. That development directory is excluded from release media. Eleven images replace rejected leaves; the extra `Venice_1491` image is byte-identical to its already accepted witness. No new image redistribution permission is inferred.

The author subsequently requested import of elements-dh commit `675d6cda51e876cf9610a685c7adf9a9f9e2a6bb`. Exact selected-item deltas are overlaid during the build; the frozen input snapshot is unchanged. `136K7I` (Girard, Amsterdam 1629) and `5ZF83O` (Girard, The Hague 1627) now have the committed title/imprint transcriptions, checked against the two committed ProQuest images. Those images are preserved only in `review/upstream_assistant_675d6cd/images/`; no new release-image permission is inferred. The English translations are preserved as separately identified source data in the import audit, outside the release schema. The import also records Girard’s publisher spelling, Alcala’s identifying title/equivalent book-range notation, the corrected Rome 1574 / Frankfurt 1607 MPG source associations, and a new unverified Internet Archive source lead for `70Q8M8`. The latter still lacks title text. Other changes confirm existing decisions or concern bookkeeping/out-of-population items; they do not change corpus memberships. Complete before/after rows, Git blob IDs, provenance and source-copy overlays are in `scripts/inputs/upstream_assistant_commit_675d6cd.json`.

The author approved the 20-case pilot and the scheme on 21 November 2026. The operational definitions are in `scripts/inputs/approved_classification_scheme.json`; the current source readings are in `semantic_review.json`. Production annotations prefixed `tp_` now distinguish these readings from historical lexical markers. There are **247 source-reviewed items**, all covering the 23 active categories with explicit uncertainty where warranted. This includes the prior 29 new full reviews (24 assistant leaves, two Girard leaves and three resolved source-queue cases), 44 further individual own-leaf readings during release preparation on 22 November, plus completion of both methods for the 146 previously partial reviews. Own-image hashes were verified; original unassessed decisions are retained in `scripts/inputs/method_completion_2026-11-21.json`. Of 770 currently matched/corrected leaves, **523 have not been started**; the other 69 retained items are outside that evidence scope. The reading order is purposive/alphabetical, not a random sample. Missing assignments never mean a negative finding. **Philological method and symbolic method are active under `approved-2`, by the author’s instruction.** Symbolic method has 6 yes / 239 no / 2 uncertain (yes/no denominator 245); philological method has 4 yes / 239 no / 4 uncertain (denominator 243). Each method remains unassessed for 592 retained items. These partial counts are not corpus prevalence estimates. The original pilot and initial method-activation records retain their historical decisions.

`item_reviews.json` documents 24 advertised person-role relationships and 22 visual inclusion rationales. These separate method originators, presenters, source authors, translators and editors; no cross-name authority identity or textual lineage is inferred. Imported names not attested on the selected leaf remain unreviewed. `catalogue_inclusion_reviews.json` adds explicit Mathematics-subject provenance for 102 existing catalogue IDs, with item-specific visual rationales taking precedence. This supports inclusion in the mathematical research collection; it does not automatically establish an Elements edition.

`catalogue_metadata_snapshot.json` retains selected records from a pre-existing USTC crawler export, with the source-file hash. Its original crawl date is unknown; it is not described as a live catalogue audit. Sixty-five unknown formats are completed only where the existing identifier, year and place match and all retained copy records give the same explicit format. Conflicts and the assistant’s assigned missing texts are excluded. The original research inputs remain untouched.

The 21 November live USTC bibliography audit is recorded separately in `scripts/inputs/ustc_verification.json`: 98 cited working-draft keys dated before 1700 were examined, with 93 verified or author-selected keys mapping to 88 distinct dataset items and five unresolved keys. Seventy-five previously empty `items.ustc_id` cells are completed; the bibliography gains 80 IDs. Catalogue excerpts, exact source URLs, searches, aliases and author-authorized suffix assignments are retained in that audit. `build_dataset.py` reapplies the verified IDs without altering the frozen selected-input snapshot, item membership or other bibliographic fields. This live audit is distinct from the older crawler snapshot described above.

The arithmetic pair `ustc-27`/`ustc-52` is merged under `ustc-27`, retaining both source IDs and the alias. Both identify the same Saradin, Paris 1632 title and Gallica witness. At that stage this changed comparison membership from 812 to 811 (260 Elements / 551 other), with geography at 290; the subsequent assistant intake gives the current populations above. The globe pair is now merged under `ustc-33`: the author corrected `ustc-59` from USTC 6001925 (Daniel) to USTC 6017044 (Pacard, Paris 1618) and explicitly confirmed the duplicate. Both original images have identical hashes. The alias and source-copy IDs are retained; the existing `ustc-33` transcription and 23-category review are unchanged. The audit in `scripts/inputs/globes_merge_2026-11-22.json` preserves prior records and the superseded Daniel search. This closes the last source-identity conflict and reduced that checkpoint’s items/comparison/other to **839 / 807 / 548**, before the later boundary decisions above; Elements scopes and the 770 accepted leaves are unchanged.

The author resolved the bibliographic boundaries for `Venice_1491`, `4ZSED7` and `D40ZCO`: all three are mathematical books outside Elements. Their own-leaf Euclid-name/relation annotations remain independent of this bibliographic decision.

`review/metadata_audit.json` inventories metadata gaps and possible duplicate/relationship problems without automatically merging same-year works or identifying people from names. Its 353 empty short-title cells and 388 unknown formats are missing values, not diagnosed errors; title text remains available separately for most short-title gaps. Two items lack both a short title and usable transcription. All dates and bibliographic languages are populated. Person authority identification and item-specific inclusion rationales remain incomplete. No regional classification is inferred. Regenerate this inventory with `python3 scripts/audit_metadata.py`.

Forty-nine previously empty short titles were supplied as normalized identifying headings from individually inspected leaves, with references in `metadata_corrections.json`; frozen metadata is unchanged. Corpus reading also removed an imported duplicate title block (`5J1UUA`) and restricted three multivolume imports (`Cologne_1591`, `Cologne_1607a`, `Frankfurt_1607`) to their inspected first-volume titles. At that earlier checkpoint the additional source conflict `EW54CX` identified a geometry/perspective item but has a Nicandrus sermon image and text; it was withheld as a dataset-agent case. The different imported and inspected imprints for `Leiden_1615` and `London_1661` were also withheld as dataset-agent printing/issue conflicts; same title and year are insufficient to substitute another issue. Those checkpoint queues are superseded by the source-queue follow-up and completed assistant intake above. The subsequent author-confirmed globe merge closes the last source conflict.

`review/semantic_coverage.json` lists reviewed, pending and ineligible item identifiers. Regenerate it with `python3 scripts/audit_semantic_coverage.py`. `semantic_followup.json` records specific unresolved issues, including the cropped `Cambridge_1703` imprint and the inclusion boundary of Hardy’s Erasmus civility translation. `method_activation.json` records the author’s superseding instruction, prior method decisions and initial review scope; `history/approved_classification_scheme_approved-1.json` preserves the earlier scheme. Reyher/Moore supply explicit symbolic positives; the Boethius manuscript-correction claim and two Cologne collation claims supply philological positives. Less specific source wording remains uncertain.

The `review/` materials are development review outputs, excluded from a final deposit unless explicitly promoted and documented. The package remains incomplete. Manuscript revision is separate.

## Reproduce and validate

Python 3.10 or newer is sufficient; no third-party libraries, original checkout, internet service or API is required for normal use.

```sh
python3 scripts/validate_dataset.py
python3 scripts/validate_review.py
python3 scripts/audit_semantic_coverage.py
python3 scripts/reproduce_paper_numbers.py
```

Run these commands from `dataset/`. The final command calculates corpus distributions, mediation counts, canonical-identity rates and Jesuit comparisons directly from the package CSVs, writing JSON to standard output. It does not change the manuscript.

To regenerate the CSVs, schemas and codebook from the bundled selected-input snapshot:

```sh
python3 scripts/build_dataset.py
python3 scripts/validate_dataset.py
```

The build reuses the already distributed permitted images. Initial media import requires `--media-dir` pointing to the original image store. `capture_inputs.py` is a maintainer import utility; it requires the research repository and an explicitly supplied source checkout. It refuses to overwrite an existing snapshot without `--replace`. The optional maintainer OCR-screening utility, `audit_source_evidence.py`, additionally requires Tesseract and the relevant language packs; it is not needed to build or validate the package.

## Provenance and limits

The bibliographic metadata and retained analytical decisions come from the research repository’s frozen inputs. Full title/imprint transcriptions, source-copy rights, corpus membership and explicit related-item metadata were imported separately from `elements-dh` on 21 November 2026. These additive imports do not implicitly replace the frozen analytical metadata. Author-approved date and place normalization is recorded separately in `scripts/inputs/curation.json`. Source paths and SHA-256 hashes are recorded in `scripts/inputs/provenance.json`; the selected records required to reproduce this package are bundled in `scripts/inputs/research_inputs.json`.

The original study did not preserve a complete raw-to-matrix reconstruction. Historical recovery has now restored the exact rules for 38 exported marker categories and the provisional eight-way assignments for all 78 comparison reference items. Source material is preserved in `scripts/inputs/recovered/`, with Git and chat provenance. The historical source is the June chat **Reassess title page trends** and the pre-cleanup Git revision `94fd7485f1eb47a8c6d960efa3c7915531853058` of `elements-dh`.

Replaying the recovered rules reproduces all 30,856 checked historical decisions. Applying those same predicates to each item's own extracted features instead produces 39 disagreements across 21 items: some historical decisions used representative/reprint-group feature aggregates. Those differences are explicit in annotation notes and `replay_audit.json`; they have not been silently overwritten.

Historical links in `annotation_evidence.csv` identify literal, uniquely aligned spans triggering a recovered rule in an allowed field; those are computational triggers, not a recovered human-review trail. New `tp_` evidence links instead identify exact passages supporting the separately documented source readings. Visually read wording not uniquely aligned in the transcription stays explicitly image-only in `semantic_review.json`, without invented offsets. Historical type assignments are retained only where title text is available; their original algorithm searched metadata and subject labels as well as title-page text. `retained_unverified` therefore remains appropriate. Narrow semantic interpretations and claimed textual relationships still require close reading.

The bibliography's named-reference lists have been reconciled at the identifier level in `named_reference_citations.json`: 13 Clavius citation keys map to 12 items, the Jesuit list's 10 keys map to nine items, and seven Commandino keys map to seven items. Two Clavius keys both identify `Rome_1629`. This resolves the counting discrepancy without independently proving every claimed historical relationship.

Title pages document public presentation. They do not by themselves establish actual readership, circulation, teaching practice or complete book contents.
