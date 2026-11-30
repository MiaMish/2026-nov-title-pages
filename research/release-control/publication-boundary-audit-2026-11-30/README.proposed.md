# Title-page companion dataset

This dataset accompanies **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**, by Mia Joskowicz.

Version 1.0.0 is prepared for author review. This proposed README is not a publication record; a DOI and confirmed publication date will be added when the deposit is published.

## Corpus

The active corpus contains **762 items: 272 adaptations of the Elements and 490 other mathematical works**, dated 1482–1705. Retained reprints count separately. This is a selected corpus of surviving title-page evidence, not a census of mathematical printing, readership or actual educational use.

The package stores 805 bibliographic records. Thirty fixed temporary holds and 13 separately authorised full-transcription exclusions remain stored outside the active corpus. They contribute to no current corpus total, rate, comparison or printing-geography analysis. Reinstatement requires an explicit recorded decision. Exact lists and their rationale are in `scripts/inputs/temporary_corpus_hold_2026-11-23.json` and `full_transcription_corpus_exclusions_2026-11-30.json`.

Current membership is recorded in `data/annotations.csv` as `in_comparison_1482_1705=yes`; Elements membership also requires `data/items.csv`'s `bibliographic_category=Elements`. Some category IDs retain historical names for compatibility. Use their documented current membership, not an inference from the word “representatives.”

## Data and evidence

`data/items.csv` contains bibliographic records. `title_pages.csv` describes the selected leaf, transcription, illustration assessment and source status. `title_page_sources.csv` records copy-specific sources and rights. `persons.csv`, `item_persons.csv`, `places.csv` and `item_places.csv` record literal metadata associations; they do not establish fully disambiguated identities, actual readership or direction of circulation.

`annotations.csv` contains classifications; `segments.csv` contains literal passages; `annotation_evidence.csv` links decisions to supporting spans. Definitions, populations and coverage are in `classification_scheme.csv` and `CODEBOOK.md`; schemas are in `datapackage.json`. Categories overlap. Complete core review covers all 762 active accepted title texts, with 740 image-based reviews and 22 author-verified EiP texts without local images.

The 23-category core and separately documented extensions preserve item-specific readings, uncertainty, exact evidence and source hashes. Binary rates use category-specific yes-plus-no denominators; some descriptive article tables instead use all assessed or all eligible pages. Missing scope, unavailable sources, uncertain interpretations and negative decisions are distinct states.

Frozen readings were made by research agents under author-defined or author-approved rules, with author corrections and specified scope resolutions. This does not imply individual author verification of every agent reading or independent human double coding. Institutional measures can include named source authors and accompanying-work contributors. Their scope must not be reduced silently to principal adapters.

Historical lexical classifications and recovered heuristics are preserved with their methods. They are distinct from source-reviewed semantic readings and use their own documented input populations. In particular, the historical novelty marker is not a reviewed census of substantive innovation. Dated historical counts are not current corpus totals.

## Reproduction

Two tasks must be distinguished:

1. **Reconstruct and validate the dataset from bundled frozen inputs.** Python 3.10 or newer and the standard library suffice. From this directory, `python3 scripts/build_dataset.py` rebuilds generated tables and documentation; `python3 scripts/check_standalone.py` validates them and tests an isolated byte-identical rebuild. The checker refreshes `validation/` records and `SHA256SUMS`. For a read-only dataset check, use `python3 scripts/validate_dataset.py`.
2. **Reproduce the article's quantitative analyses from the released dataset.** The proposed publication package will document a separate workflow in `analysis/README.md`, with NumPy, SciPy and Matplotlib dependencies, category mappings, filters, denominators, adapter-profile clustering and multiple-testing families. **This analysis layer must be implemented and checked before this paragraph is converted into final runnable instructions.**

Neither completed workflow should require the research repository, manuscript repository, unpublished archives, network services or LLM access. Reproducibility starts from frozen annotation decisions and metadata. Recovered prompts and attribution records document parts of the annotation process; the complete original LLM execution context was not preserved, so original semantic coding is not claimed to be regenerable end to end.

## Methods, provenance and limitations

Necessary scheme versions, readings, prompts, author decisions, corrections and frozen reconstruction inputs are retained in `scripts/inputs/`. Selected-leaf wording describes advertised presentation, not the full contents or use of a book. Metadata-defined corpus membership is preserved even where a selected leaf advertises accompanying or other Euclidean material. Joint adapter profiles remain joint in profile geography; pooled per-person geography is a separate supplement. Study regions are fixed analytical groupings, not modern countries or dated sovereignties.

Development chronology belongs in `CHANGELOG.md` and methodological provenance. Historical attachment paths identify original evidence locations and do not imply that every attachment is bundled. Public source links, leaf identifiers and hashes distinguish available evidence from non-redistributed witnesses.

## Rights and citation

Research contributions and documentation are CC BY 4.0; code is MIT. Third-party materials retain their own rights. Only 25 matching-copy permitted images are bundled. Image rights, transcription rights and catalogue-data rights are separate; unknown imported-text rights are recorded rather than asserted cleared. See `LICENSE.md` and the source tables for limitations and attribution. Final publication requires the author's recorded disposition of remaining rights questions.

Use `CITATION.cff` for citation details and `SHA256SUMS` to verify the package. No DOI is supplied until one is assigned.
