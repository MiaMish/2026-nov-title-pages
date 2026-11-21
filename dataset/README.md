# Framing Communities of Learning

Companion dataset for **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**.

**Status: incomplete. Version 0.5.0, prepared 21 November 2026.** This development package has not been deposited in Zenodo. Data, documentation and research classifications use CC BY 4.0; scripts use MIT. Third-party image and transcription rights remain separate; see `LICENSE.md`.

## Scope

The package contains 845 bibliographic items, all dated within 1482–1705, with explicitly recorded research populations:

| Population | Items | Counting unit |
|---|---:|---|
| Comparison corpus, 1482–1705 | 812 | 260 Elements and 552 other mathematical representatives |
| Elements representatives, 1482–1705 | 260 | Period-restricted representatives with author-corrected categories |
| Elements print-geography corpus, 1482–1705 | 291 | Author-corrected subset of the frozen geography source population |

These populations overlap; their counts must not be added. The 845 retained records start from the 812 comparison representatives and 33 additional items in the period-restricted frozen geography source population. One of those additional items, Stevin's Rotterdam *La castrametation* (`1QQS64`), is now categorized as other mathematical book and excluded from Elements geography; it remains as a related-item witness for the Leiden item (`RH6KEE`). Both Stevin items were reclassified by the author. Borelli's `Rome_1679` remains Elements, with unknown book coverage. Out-of-period and undated items from the former unrestricted Elements population, and their exclusively related records and media, are excluded. Membership is encoded by `in_...` annotations. An item is a neutral research unit; the terminology does not resolve historical distinctions between editions, impressions, versions and reprints.

By author instruction, the slash-dated items `London_1680–81`, `Mainz_1611_1612` and `bib-248` are dated to 1680, 1611 and 1491 respectively. Both year fields use the selected year; source date strings are preserved in item notes. Printing-place identities normalize Firenze to Florence and Louvain to Leuven; `place_as_recorded` retains the original wording.

The bibliographic language of Carducci's `Alcala_1637` is corrected to Spanish by author instruction; the former Dutch/Latin metadata is documented in notes. These decisions are recorded separately from the frozen inputs.

## Catalogue inclusion and related items

The catalogue cited by the inclusion reason **included in 'Euclid in print' catalog** is Benjamin Wardhaugh, Philip Beeley and Yelda Nasifoglu, [*Euclid in print, 1482–1703. A catalogue of the editions of the Elements and other Euclidean works*](https://zenodo.org/records/4269490) (2020), DOI: 10.5281/zenodo.4269490.

That reason is assigned to 222 items explicitly tagged `origin_eip_csv` in the imported `elements-dh` corpus metadata. This is a documented provenance check, not a new item-by-item audit of the catalogue PDF. Absence of that tag does not prove absence from the catalogue; other inclusion reasons require separate evidence.

`reprint_of` contains 98 in-package related-item links: 85 from the explicit field in `elements-dh`'s selected-studies metadata export, and 13 additional links from unambiguous two-member reprint clusters. Cluster-derived links identify their source cluster in item notes. Reciprocal and forward-date links are not treated as a chronological genealogy. Three further external-target references are preserved in notes and the source snapshot rather than used as broken foreign keys or reasons to expand the corpus.

## Layers

| Layer | Resources |
|---|---|
| Historical evidence | Bibliographic metadata in `items.csv`; `title_pages.csv`; `title_page_sources.csv`; images and transcriptions in `sources/` |
| Researcher interpretation | `segments.csv`; `annotations.csv`; `classification_scheme.csv`; person/place identifications and relationships; historical regions |

`bibliographic_category` is a researcher categorization retained in `items.csv` for convenience. Source metadata and research interpretation remain distinguishable through the codebook, annotation methods and snapshot references. Bibliographic languages are recorded in `items.csv`; claims such as “translated from Greek” are separate textual segments and interpretations.

## Files

`data/` contains 14 CSV resources. `datapackage.json` supplies field schemas, primary and foreign keys, row counts, checksums, asset checksums and completion status. `CODEBOOK.md` defines every column and the counting rules. `classification_scheme.csv` defines the categories. Some resources have headers only because no verified records have yet been established for them; this is distinct from a negative research finding.

Each item has one title-page record. `title_page_sources.csv` preserves multiple source-copy references, access links and rights statements without treating them as additional items. Only a matching image with recorded redistribution permission is included. Image files keep their original format and are copied without modification. The existence of a file does not establish researcher examination. Copy-specific visual readings and author decisions are recorded in `scripts/inputs/source_evidence.json`; source-comparison outcomes are recorded separately from physical-copy provenance. Visual agreement does not reconstruct the original copy used for an imported transcription. `title_page_status` distinguishes established printed pages, the author-approved handwritten substitute, an absent title page, and unverified cases.

## Title-page evidence assessment

Seven missing title transcriptions were recovered by visual reading: `Venice_1491`, `4ZSED7`, `MM0YD0`, `Venice_1647`, `2BRI1Z`, `bib-90` and `WNYVAP`. Their methods and source qualifications are explicit. Newly supplied public-domain images are credited to Boston Public Library, Universitätsbibliothek Heidelberg and ETH-Bibliothek Zürich. The Boston mathematical section is catalogued as 1492; its undated title leaf is retained under the author's 1491 item date, with the discrepancy documented.

`s.l_1650` has no title page; the available `Venice_1482` leaf is the opening of Book I rather than a separate title page. Both remain bibliographic records and are excluded from title-page analysis by author decision. The author has approved the handwritten title of `bib-174` for equivalent analysis, but its wording remains unavailable.

All 845 items now have an explicit `source_comparison_status`:

| Outcome | Items | Meaning |
|---|---:|---|
| matched | 710 | Visual title/work and available-imprint agreement |
| corrected | 20 | Documented source-based corrections to imported text |
| conflicting | 37 | Unresolved work, printing, volume, page or text mismatch |
| no_local_image | 60 | Imported text retained as explicitly unverified |
| missing_transcription | 16 | No usable text, including two question-mark placeholders |
| absent | 2 | Bibliographic-only records described above |

This is an identity and substantive-text comparison, not exhaustive diplomatic proofreading or proof of the original physical-copy provenance. The item-specific audit, image filenames and SHA-256 hashes, corrections and limitations are in `scripts/inputs/source_comparison.json`. Seven previously recovered visual readings retain their more detailed witness records in `source_evidence.json`. The initial OCR screen in `source_screen.json` is provenance for triage, not validation.

The package distributes 790 usable transcriptions and 25 matching images with recorded redistribution permission. Conflicting, missing-text and absent-title-page records have no distributed transcription, segments or title-page semantic classifications. Original imports remain in the frozen snapshot, so exclusions are reviewable. The 60 texts without a usable local image remain unverified; retaining them does not assert that their source-copy identity is established. Correcting a transcription does not validate the historical classifications attached to its surviving passages.

The review detected a systematic mismatch between numbered `ustc-` item keys and local image filenames. Visually supported associations are documented, but a reassignment does not transfer another source row’s permissions. Images without a confirmed matching copy/rights association are not bundled. Multivolume transcriptions corrected in this pass are restricted to the inspected general or specified volume title; unseen additional volume titles are not combined with it. Missing or withheld text does not establish that a historical title page never existed.

Historical extraction strings joined by ` | ` are split. Only uniquely located literal transcription spans are published as segments, with exact character offsets. Ambiguous and unmatched extractions are retained as provenance in `scripts/inputs/segmentation_audit.json`; they are not treated as continuous text or supporting passages. Category assignments remain unverified interpretations. Illustration coding excludes printer's devices, small ornaments, basic frames and bleed-through; scenes, portraits and mathematical diagrams qualify. Values remain unknown except for individually examined pages.

## Reproduce and validate

Python 3.10 or newer is sufficient; no third-party libraries, original checkout, internet service or API is required for normal use.

```sh
python3 scripts/validate_dataset.py
python3 scripts/reproduce_paper_numbers.py
```

Run these commands from `dataset/`. The second command calculates corpus distributions, mediation counts, canonical-identity rates and Jesuit comparisons directly from the package CSVs, writing JSON to standard output. It does not change the manuscript.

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

`annotation_evidence.csv` links only literal, uniquely aligned spans that themselves trigger a recovered rule in an allowed field. These are computational triggers, not a recovered human-review trail. Historical type assignments are retained only where title text is available; their original algorithm searched metadata and subject labels as well as title-page text. `retained_unverified` therefore remains appropriate. Narrow semantic interpretations and claimed textual relationships still require close reading.

The bibliography's named-reference lists have been reconciled at the identifier level in `named_reference_citations.json`: 13 Clavius citation keys map to 12 items, the Jesuit list's 10 keys map to nine items, and seven Commandino keys map to seven items. Two Clavius keys both identify `Rome_1629`. This resolves the counting discrepancy without independently proving every claimed historical relationship.

Title pages document public presentation. They do not by themselves establish actual readership, circulation, teaching practice or complete book contents.
