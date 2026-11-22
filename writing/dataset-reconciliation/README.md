# Manuscript numbers and dataset reconciliation

These are paper-preparation deliverables for Mia, separate from the Zenodo dataset. The active manuscript is `writing/working-draft/main.tex`. On 22 November the author requested application of all supported reconciliation, with explanations and alternatives for remaining work placed directly in its todos. That edit is a separate manuscript pass; the calculation scripts never edit it.

- `claims.csv`: 321 calculation rows recording manuscript locations, existing claims, populations, units, supported values, definitions and proposed revisions. Several rows can address one claim. Locations and existing-claim wording refer to the preserved pre-edit manuscript inventory; they are not current line numbers after this application pass.
- `calculation_evidence.json`: contributing item IDs, source coverage, matched strata, dataset hashes and manuscript source hash.
- `paper_numbers.json`: descriptive counts and comparisons, with reviewed classifications and historical lexical measures kept distinct.
- `inputs/`: manuscript-specific inventory and crosswalk inputs.

Recalculate from the repository root:

```sh
python3 writing/dataset-reconciliation/reconcile_numbers.py
python3 writing/dataset-reconciliation/reproduce_paper_numbers.py > writing/dataset-reconciliation/paper_numbers.json
```

Both scripts read the single current `dataset/` folder. The reconciliation uses its saved manuscript inventory by default and never edits manuscript files. These files are for revising the paper and are not included in the dataset deposit.

## Research needed by the current manuscript, including comments

The 23-category source pass is complete. That does not by itself support every argument in the pre-reconciliation manuscript. The earlier city-only/profile replacement is a proposed narrowing, not a completed regional or person-level analysis.

| Pre-edit manuscript location | Claim or planned analysis | What is needed to retain it |
|---|---|---|
| 103, 369 | Individual-adapter total and 70 of 97 publishing in one city | Bounded identity and role reconciliation for contributors to the Elements corpus, including variants and joint attributions; then count actual individuals. Current complete-string profiles are not people. |
| 386 (comment), 396–404 | Single-city, single-region, interregional and multi-region adapter/edition distributions; 3/34 profiles and 30/179 editions | Define the regional scheme and population; map the 55 printing cities occurring in current Elements representatives; decide individual-person versus explicitly labeled profile grouping; recalculate all rows and denominators. |
| 191, 198–212 (comments) | 78 non-Elements references and eight mutually exclusive types | Establish the current reference cohort and either review the eight-way typology or replace it explicitly with approved overlapping source categories. Historical heuristic labels are not verified semantic types. |
| 329–361 (comments) | Five mediation comparisons and at least one/two markers | Define the reviewed marker set and composite counting rule, including uncertainty/missing coverage. Existing atomic readings support recalculation; old broad method/order and composition markers are not identical to narrower reviewed categories. |
| 371, 373 | French printing outside France; named Clavius/Commandino connections | Bounded calculations and cited-set crosswalks exist. Apply qualified wording and current counts. Advertised connections do not establish actual circulation or a verified genealogy. |
| 419–486, including 439–449 comments | Credentials; Jesuit visibility by language; features, format and book coverage | Reviewed calculations exist, including recent credential decisions. Use explicit mention and category-specific assessed denominators; do not equate affiliation visibility with Jesuit authorship. Political/religious explanations require contextual evidence or remain qualified interpretations. |
| 506, 525, 544 | Restoration/adaptation changes by language and time | Period/language calculations exist; broad uniform trends are not supported in every category. Use the agreed category-specific observations or undertake a separately defined stronger test. |
| Figure captions, citation notes, appendices | Primary-source quotations, edition identities, credits and bibliography | Apply the recorded case/citation corrections; complete outstanding bibliographic identifications and figure credit/publication-permission checks. This is separate from authority-link or regional enrichment. |

Recommended scope if retaining the regional and individual-adapter argument: a bounded Elements-contributor identity/role audit plus explicit regional mapping. External VIAF or other authority URLs are useful supporting references, not substitutes for identity decisions and not mandatory for every person. Restore regional tables when actual assignments are populated; do not restore empty placeholders as a proxy for this research.

A printing-place distribution alone does not establish where books were read, how authors travelled or actual circulation. Those claims need separate evidence or appropriately restricted wording. The 52 suspected reprint links are candidates, not a verified lineage.

The 21 duplicate merges and other source corrections can later be reconciled with elements-dh through the preserved provenance. No upstream metadata has been changed by this release work. The preceding audit identified this scope; the subsequent author-authorized manuscript pass applies supported revisions and records unresolved work directly in `main.tex`.

## Applied manuscript pass

The active draft now distinguishes the 777 bibliographic comparison items from its 734 verified title texts (245 Elements / 489 other mathematics). It uses the reviewed categories as primary evidence, category-specific denominators, explicit source coverage, corrected selected-set claims and language comparisons. Historical person/region working numbers are flagged as provisional; commented plans retain explanations of the required research and narrower alternatives. Existing editorial todos unrelated to reconciliation remain.

Regenerate the manuscript chart with:

```sh
python3 writing/dataset-reconciliation/render_corpus_figure.py
```

This reads explicit current comparison memberships and `year_start`; it uses matplotlib and writes only the working-draft chart. The chart is separate from the standalone Zenodo dataset. The retained `claims.csv` and its source hash remain a record of the earlier claim inventory, not a purported extraction of the newly revised draft.

Metadata comparisons collapse pipe-separated values only when they agree after whitespace/dash normalisation; genuine conflicting or question-mark values remain unresolved. This affects two non-Jesuit book-coverage records and gives a 158-item resolved denominator. Blank metadata and unresolved metadata are distinguished in the manuscript caption. No released CSV values were altered.
