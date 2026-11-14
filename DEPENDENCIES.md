# Dependencies and repository separation

The title-page research was separated from `MiaMish/elements-dh` on 14 November 2026. The new repository contains the entire former `research_analysis/title_pages/` study: report, retained data, scripts, figures, manuscript, presentation with notes, publisher guide, and October LaTeX conversion.

**The standalone report rebuild and LaTeX project have no runtime dependency on another folder in `elements-dh`.** The original external inputs listed below are now retained locally. The application, metadata editing system, OCR workflows, and the earlier `elements-title-pages` web repository were not moved.

## Original cross-folder dependencies

| Original location in elements-dh | What used it | Local replacement |
|---|---|---|
| `ocrflow/store/items_metadata/items_print.csv` | `build_format_material_analysis.py` for format/diagram metadata; `build_print_geography.py` for year, city, language, and edition information | `data/metadata/items_print.csv` |
| `ocrflow/store/items_metadata/metadata_elements_print.csv` | `build_author_editor_portfolios.py` for Elements membership; `build_print_geography.py` for its frozen population | `data/metadata/metadata_elements_print.csv` |
| `ocrflow/store/items_metadata/cluster_items.csv` | `build_print_geography.py` for edition-to-reprint-cluster links | `data/metadata/cluster_items.csv` |
| `ocrflow/store/items_metadata/clusters.csv` | `build_print_geography.py` to identify reprint clusters | `data/metadata/clusters.csv` |
| `ocrflow/store/items_metadata/title_page.csv` | `build_print_geography.py` for explicit language-transfer metadata | `data/metadata/title_page.csv` |
| `research_analysis/edition_classification/data/edition_subject_classifications_reviewed.csv` | Earlier reviewed subject evidence for 155 editions, needed for provenance and future reworking of the joins; retained report scripts already read joined matrices | `data/raw/subject_classifications_reviewed_overlap.csv`, copied unchanged |
| `research_analysis/common/scripts/check_base_keys.py` | Shared integrity checker, originally also checking edition classification and dotted lines | `scripts/check_base_keys.py`, scoped to this repository's frozen populations and snapshots |
| Parent-directory layout and repository-root command paths | Three metadata readers and documentation assumed the old checkout structure | Local paths and repository-root commands in `RUNBOOK.md` |

The existing five `data/analysis_ready/` matrices travel with the study. They are a further essential dependency, already internal to the old folder, because a complete reconstruction of all historical joins from raw evidence was not preserved. Copying the earlier classification evidence improves provenance but does not close that existing reproducibility gap.

## Snapshot provenance

The five metadata CSVs match the original study's SHA-256 checksums exactly. They were recovered from source commit `85e2936a67c984956770b8217aff53ae1b02e78f` rather than copied from newer live metadata. The reviewed classification file is unchanged since that commit. See `data/imported_sources.json` for hashes, source paths, and the source checkout HEAD at export.

`data/base_keys/original_metadata_checksums.sha256` retains the historical manifest; `metadata_checksums.sha256` uses the new local paths. The corpus is still frozen at 909 title pages, 843 representatives, 286 Elements representatives, and 320 editions for print geography. Updating the parent project's metadata does not update this repository automatically.

The export starts a fresh Git history. Earlier file history remains in `elements-dh`. The original study folder was last committed there in the consolidation at `85e2936a67c984956770b8217aff53ae1b02e78f`; the newly added writing materials were carried over from the working tree.

## Software dependencies

| Task | Requirements |
|---|---|
| Read report, manuscript source, tables, or figures | A text/PDF/image viewer; no Python or original checkout required |
| Rebuild analyses | Python 3.10 or newer; NumPy, pandas, matplotlib, seaborn, and scikit-learn, with version ranges in `scripts/requirements.txt` |
| Optional HTML reading packet | Python Markdown, also listed in the requirements |
| Compile October manuscript | A LaTeX distribution with pdfLaTeX, BibTeX, natbib, plainnat, and the packages listed in `writing/october-2025-latex/main.tex`; the included `images/image1.png` is required |
| Commit and push | Git and a separately configured remote; no remote or hosting repository was created by the extraction |

Plotting caches use the platform's temporary directory and can be overridden using the usual Matplotlib/cache environment variables. There is no dependency on a Mac-specific `/private/tmp` location.

## Research sources outside this repository

These are research/provenance connections, not prerequisites for rebuilding retained results:

- Full title-page images/transcriptions and complete book facsimiles remain in the original project's datasets and external repositories. This research folder never contained the complete primary-source image corpus. Major claims still need checking against those sources.
- The OCR, LLM feature extraction, human-review interface, and metadata-authoring workflows remain in the original project and related web application. Extending the extraction process requires those tools or a replacement; reading or rebuilding the retained analyses does not.
- Historical web links and bibliography links in the manuscript remain source references. The scripts do not call them, the Huma-Num server, Ollama, or an API.
- The report references `supporting_notes/REPORT_CASEBOOK_SHORTLIST.md`, a shortlist already absent before separation. The inline case clusters survive. This extraction does not recreate that missing historical file.
- Bibliographic gaps and conflicting years in the October draft remain documented in its LaTeX README. They are not new dependencies created by this move.

## Verification

Run `python3 scripts/check_base_keys.py` and `python3 scripts/rebuild_report.py` from this repository root. The separation was checked in an isolated directory, including a full rebuild of the ten analyses and validation of all 38 cited report artifacts. See `RUNBOOK.md` for setup.

The rebuild reproduced the retained tables with one pre-existing typographic variation: one `elements_books` value in `controlled_same_person_pairs.csv` is `1-16` from the frozen metadata and `1–16` in the retained table. The original table bytes were kept during extraction; counts and comparisons are unchanged.
