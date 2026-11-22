# Dataset completion checklist

Working document only; exclude it from the Zenodo deposit. Status checked against the current working dataset on 22 November 2026. The source follow-up and classification pass were completed on 21 November; no additional classifications are claimed by this status update. The supplied assistant findings and elements-dh commit `675d6cda51e876cf9610a685c7adf9a9f9e2a6bb` are incorporated.

The aim is a trustworthy dataset grounded in the sources for **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**. Historical counts, classifications and manuscript statements are not targets to preserve. Recovered analyses are leads and provenance; their rules, results or memberships may change when the evidence warrants it. Manuscript reconciliation remains separate.

This is the current checklist. It supersedes the earlier checkpoint totals, statements that no assistant findings had arrived, and the provisional/all-unassessed policy for the two method categories. Historical inputs, prior item reviews and author decisions remain in the referenced evidence records.

## Current state

**Active task: continue source-based classification of the 555 accepted leaves not yet reviewed.** All 203 started reviews cover all 23 active categories, with uncertainty recorded explicitly. The dataset-agent source queue has three resolved cases and one evidence-dependent case (`ustc-59`); that remaining case does not block classification of other identified leaves. Section 2 remains deferred by author instruction, not completed. The dataset is not ready for release.

| Population or output | Current count |
|---|---:|
| Retained bibliographic items, 1482–1705 | 842 |
| Comparison representatives | 810: 259 Elements / 551 other |
| Elements representatives | 259 |
| Elements print-geography items | 288 |
| Matched title-page records | 707 |
| Corrected title-page records | 51 |
| Unresolved source conflicts | 10 |
| No usable local image; imported text explicitly unverified | 55 |
| Missing usable transcription or matching title-page witness | 17 |
| Established absent separate title page | 2 |
| Exported transcriptions | 813 |
| Distributed images with recorded matching-copy permission | 25 |
| Accepted leaves eligible for classification | 758 |
| Reviews covering all 23 active categories | 203 |
| Partially completed reviews | 0 |
| Eligible leaves not yet reviewed | 555 |
| Retained items outside accepted-source scope | 84 |

The analysis populations overlap and must not be added. Matched/corrected establishes title/work and available-imprint agreement, not exhaustive diplomatic proofreading or the original physical-copy provenance. Missing images do not establish that a book lacked a title page.

The current package is incomplete. Root `data/analysis_ready/`, frozen metadata and original selected inputs are retained research evidence, not disposable output. Dataset corrections are explicit overlays; these counts do not replace the historical report’s frozen denominators implicitly. Membership revisions are recorded in `dataset/scripts/inputs/curation.json`, `item_merges.json` and `research_assistant_findings.json`.

## 1. Establish source evidence

### Assistant findings incorporated

- [x] Incorporate the 28 supplied findings: **24 selected leaves accepted/corrected, three matching title-page images unavailable, and `ABSZLW` removed completely**.
- [x] Preserve all twelve supplied images unchanged in `dataset/review/research_assistant_2026-11-21/images/`. Eleven replace rejected leaves; `Venice_1491` is byte-identical to its previously accepted Boston witness. These development attachments add no new release-image permissions.
- [x] Record prior discrepancies, original metadata, supplied-image hashes, source links, catalogue excerpts and outcomes in `dataset/scripts/inputs/research_assistant_findings.json`. The readable item summary is `dataset/review/research_assistant_2026-11-21/README.md`.
- [x] Rebuild transcriptions, segment offsets, evidence links and affected analysis memberships; preserve the frozen imports.

Specific decisions now applied:

| Item(s) | Current decision |
|---|---|
| `144JC3` | Replace the wrong leaf with the supplied Ferrara 1586 title; retain 1586. |
| `1496` | Use the printed contents-title block, as requested; do not substitute the following laudatory poem. |
| `Amsterdam_1652`, `Bamberg_1677`, `GDC2CP`, `GDIHEX`, `Lyon_1674`, `Lyon_1690`, `MorisS-21-6`, `MorisS-4-2`, `ZQIHYL` | Use the supplied matching historical title leaves and their checked/corrected transcriptions. |
| `Cologne_1612` | Fresh reading confirms 1612; the earlier 1611 comparison was a reading error. |
| `Frankfurt_1654` | Retranscribe the inspected *Posteriores libri IX* title only; do not combine it with an unseen volume-one title. |
| `Paris_1500` | Retranscribe the selected Sacrobosco title, including the Boni Latensis astronomical-ring clause. |
| `Paris_1565a` | Correct to Archimedes’ *Premier livre des choses egallement pesantes*; remove the former Elements title, hydrostatics transcription and superseded related-item link. Exclude from Elements geography. |
| `Rome_1593` | Correct to Possevino’s *Iudicium*, Lyon, Buisson, 1593; clear the superseded format/book coverage and exclude from Elements-only populations. Keep the stable key. Comparison-corpus inclusion remains a separate boundary question. |
| `MorisS-21-9`, `bib-102`, `bib-119`, `bib-13`, `bib-198` | Use 1639, 1653, 1634, 1575 and 1673 respectively in current dataset records. Preserve the old dates in provenance. |
| `bib-119` | Use USTC 1007141 and Dutch; matching catalogue records support Amsterdam 1634 and octavo. |
| `bib-13` | Use USTC 23464 metadata: Jean de Merliers, Paris, 1575, quarto. The title leaf prints Gorbin; catalogue spelling Gourbin is identified as catalogue information. |
| `bib-198` | Retain USTC 3091676 after live verification established that it identifies the corrected 1673 printing. |
| `MorisS-25-8`, `bib-179` | Retain the accepted date discrepancies: 1659 item / 1658 leaf, and 1641 item / 1628 engraved plate. Earlier printing/later publication is the assistant’s accepted assessment, not independently reconstructed issue history. |
| `bib-247` | Use the supplied printed prefatory verse as the opening-title witness. No bibliographic title, imprint or date is asserted from the leaf; the follow-up BEIC leaf resolves the former `[ol?]` as **di**, and corrects the second line to **el primo grado**. |
| `8DP4C1`, `Cambridge_1665`, `bib-1` | Matching title-page image unavailable; imported text remains withheld. This does not mean the books had no title pages. |
| `ABSZLW` | Exclude completely from the current corpus and dependent exports; retain the original snapshot and review as provenance. |

Historical feature strings and classifications for the replaced works/pages of `Rome_1593`, `Paris_1565a`, `GDIHEX` and `bib-247` remain withheld. Fresh own-leaf reviews now supply separate `tp_` classifications; they do not validate the superseded historical assignments.

### Additional assistant commit imported

- [x] Import exact deltas from elements-dh commit `675d6cda51e876cf9610a685c7adf9a9f9e2a6bb` (`metadata edit`). The local elements-dh checkout did not contain it; it was fetched into a temporary repository without changing that checkout or importing unrelated live metadata.
- [x] Recover `136K7I` (Girard, Amsterdam 1629) and `5ZF83O` (Girard, The Hague 1627): import committed title/imprint text and visually check the exact committed images. Preserve original long s and abbreviations. English translations remain separately identified in the source audit; they are not substituted for printed text or added as a new release resource. Both now have fresh reviews of all 23 active categories.
- [x] Preserve both ProQuest images unchanged in `dataset/review/upstream_assistant_675d6cd/images/`, outside release media; no redistribution permission inferred.
- [x] Correct `136K7I`’s publisher spelling in notes (there is no publisher column in `items.csv`); adopt the committed Alcala short title and equivalent `1-6` book-range spelling. Its Spanish language and `Rome_1679`’s Elements/unknown-coverage status were already corrected here.
- [x] Remove the misassigned Rome 1574 MPG `868386588` source association and add it under `Frankfurt_1607`. Update the retained Rome MPG `1860505074` record to its committed Public Domain Mark 1.0 statement and both-volumes note. Keep existing inspected title witnesses/reviews unchanged; the new Frankfurt access link is not itself copy verification or a reuse licence.
- [x] Add `70Q8M8`’s Internet Archive source lead: `https://archive.org/details/OEXV810_3_P2/page/n9/mode/2up`. It remains missing text pending title-leaf inspection/recovery.
- [x] Record the Rome 1574 cluster removal, bookkeeping-only source edits, already-applied decisions and out-of-population Frankfurt place normalizations without expanding the corpus or altering frozen inputs. Reordered cluster rows are unchanged memberships.

The full six-CSV before/after deltas, Git blob IDs, source-copy overlays, original missing-text statuses and image hashes are retained in `dataset/scripts/inputs/upstream_assistant_commit_675d6cd.json`. This import leaves **842 items / 810 comparison / 259 Elements representatives / 288 Elements geography** unchanged. Accepted leaves increase to **755**, exported texts to **810**, and missing-text records decrease to **17** (14 original assistant cases plus the three previously confirmed unavailable matching images). This was the import checkpoint; the subsequent dataset-agent follow-up below resolves three more conflicts, bringing current totals to 758 accepted leaves, 813 exported texts and ten conflicts.

### Remaining human research assistant assignment

The original assignment comprised 37 conflicts and 16 unavailable/placeholder texts. Of the 37 conflicts, 28 now have incorporated outcomes. The assistant remains responsible for the following **nine unresolved conflicts** and **14 still-missing texts** from the original 16, where recovery is possible. `136K7I` and `5ZF83O` are now recovered from the specified commit. The three newly confirmed unavailable-image cases above are recorded outcomes, not silently returned as unresolved identity conflicts.

| Item | Unresolved discrepancy |
|---|---|
| `bib-253` | Leaf/transcription 1585; item 1583, also the start of ephemerides coverage. |
| `bib-269` | Leaf/transcription 1625; item 1652. |
| `bib-273` | Leaf/transcription 1684; item 1685. |
| `bib-50` | Leaf/transcription 1577; item 1570. |
| `bib-99` | Leaf/transcription 1697; item 1679. |
| `ustc-15` | Leaf/transcription 1634; item 1630. |
| `ustc-23` | Wrong Malthus 1629 image; matching *Logocanon* 1626 leaf not established. |
| `ustc-26` | Inspected first-volume leaf/transcription 1623; item 1627. Volume/issue identity unresolved. |
| `ustc-8` | Leaf/transcription 1610; item 1605. |

- [ ] Resolve those nine associations with a matching work/printing/volume/leaf or independent evidence of the catalogue error. Similar titles and years alone do not establish identity.
- [ ] Recover the remaining 14 unavailable/placeholder texts where possible: `66HH5T`, `70Q8M8`, `77RUJE`, `DDUZGF`, `E7J0Y4`, `HFRLRC`, `OT231L`, `UOH868`, `V3JZK3`, `VQDBOK`, `ZNLALU`, `bib-174`, `Frankfurt_1506`, `Vicenza_1491`.

Record the exact source/copy URL or shelfmark, leaf/page reference, proposed text or metadata change, and supporting evidence. Explicitly report unavailable evidence or unresolved identity; exhaustive recovery is not assumed. The dataset agent should leave these remaining assigned cases with the assistant unless the author reassigns them.

Useful existing leads: the newly supplied Internet Archive copy for `70Q8M8` (access reference only, no recovered title text yet), and the catalogue reference to `bib-174`’s approved handwritten substitute, whose text is still unavailable. `UOH868` has a letterform plate rather than an established title page. Do not substitute the 1561 Forcadel for `ZNLALU` (1560), or an earlier Mydorge for `VQDBOK` (1638).

### Dataset-agent source queue

The four subsequent conflicts were investigated separately from the human assistant’s assignment. Evidence, fetched-image hashes, catalogue excerpts, rejected alternatives and limitations are in `dataset/scripts/inputs/source_queue_followup.json`; review-only images are in `dataset/review/source_queue_2026-11-21/images/`.

| Item | Follow-up outcome |
|---|---|
| `EW54CX` | **Resolved.** Replace Nicandrus’s sermons with the photographed 1599 *Soli Deo Gloria / Ein schöner kurtzer Extract der Geometriae vnnd Perspectiuae* leaf, corroborated by USTC 694066. Author/place attribution comes from the catalogue/colophon, not an invented title imprint. |
| `Leiden_1615` | **Resolved.** Independently inspected Rome copy confirms Iacobus Marcus, Leiden 1615, agreeing with the local Leiden leaf. Replace unsupported imported Marcße imprint; retain printed `FVNDAMEMTA` with a note. |
| `London_1661` | **Resolved.** Independently inspected Tomlins copy matches the retained metadata/import. Reject Sawbridge as this item’s witness; keep dedication/frontispiece leaves outside title-page coding. |
| `ustc-59` | **Unresolved after renewed bounded search.** Live USTC 6001925 still identifies Michel Daniel, Paris 1618, with a Bordeaux copy but no digitisation. No Daniel leaf or evidence of catalogue error established. Pacard remains rejected; do not merge with `ustc-33`. Text/classifications stay withheld. |

- [x] Investigate all four cases and record outcomes; three are resolved and freshly classified.
- [ ] Obtain an identifiable Daniel title leaf, shelfmark/copy evidence or supported catalogue correction for `ustc-59`. This remains an evidence dependency, not a reason to block other classifications.
- [x] Complete the bounded initial search of the original 60 `no_local_image` records: five matching witnesses accepted, 55 explicitly unverified. Attempts and outcomes are in `source_search.json`; remaining leads belong to the dataset agent. Exhaustive recovery is not assumed.
- [x] Clarify `bib-247` against BEIC file `FL8024737`: **di**, and **el primo grado** in the second line. Retain the prior uncertain reading in the audit; no title/imprint/date is inferred from the verse.

Established exceptions remain: `s.l_1650` has no title page; the retained `Venice_1482` leaf is the opening of Book I, excluded from title-page analysis by author decision. `bib-174`’s handwritten title is approved as a substitute but its wording is unavailable. `Venice_1491` retains the author-selected 1491 date despite the Boston mathematical section’s catalogue/colophon date 1492; its title leaf is undated.

## 2. Finalize item metadata and inclusion — deferred

By author instruction, proceed directly to classifications after the source queue. The broad metadata/inclusion sweep below is **deferred, not completed**, and is not a prerequisite for reading an identified leaf. Any work/printing/leaf identity problem encountered during classification still requires resolution or withholding. Current corpus memberships remain explicit and provisional where noted; final publication will need the remaining inclusion decisions.

- [x] Apply the supplied identity/date/place/language corrections and update the curated populations explicitly. `ABSZLW` removal reduces comparison membership by one; correcting `Rome_1593` and `Paris_1565a` removes one Elements representative and two Elements geography items.
- [x] Merge `F2WVY3` into `Oxford_1705` and `ustc-52` into `ustc-27`, preserving aliases, source rows and original inputs. The Saradin merge follows matching title/copy evidence. The Pacard/Daniel globe pair remains distinct and unresolved as described above.
- [ ] Check remaining identifying metadata: title, date, language, format and book coverage where known. Optional gaps are unknown values, not diagnosed errors. The current metadata audit lists **353 empty short titles, 390 unknown formats and six items lacking both short title and usable transcription**.
- [ ] Establish inclusion rationales for the **519 items** still lacking a separately recorded basis. Currently 323 distinct items have a basis: 222 Euclid-in-print provenance tags and 121 source-reading/catalogue-subject rationale annotations, with overlap. Catalogue subject evidence does not establish an advertised title-page claim or an Elements edition.
- [ ] Resolve content/catalogue-level category boundaries for `Venice_1491`, `4ZSED7`, `D40ZCO` and `Hardy-3`. Hardy’s Erasmus civility translation is nonmathematical; its original portfolio-comparison rationale is still unestablished. Explicit Euclid wording and inherited Elements membership are separate questions.
- [ ] Decide whether the corrected Possevino `Rome_1593` (*Iudicium*) belongs in the mathematical comparison corpus. It remains provisionally included as the requested replacement; it is no longer counted as Elements.
- [ ] Recheck final memberships and related-item links after subsequent identity/inclusion decisions. Current exports contain 95 in-package related-item links; reciprocal/forward-date links are not a demonstrated chronological genealogy.

Evidence: `curation.json`, `metadata_corrections.json`, `catalogue_metadata_snapshot.json`, `catalogue_inclusion_reviews.json`, `item_reviews.json`, `item_merges.json`, `duplicate_review.json`, `research_assistant_findings.json`, `upstream_assistant_commit_675d6cd.json`, and `dataset/review/metadata_audit.json`. Input filenames in this paragraph are under `dataset/scripts/inputs/` unless a full path is given. The earlier crawler snapshot has an unknown crawl date and remains distinct from the recorded live USTC checks. Publication scope remains 1482–1705.

## 3. Produce defensible classifications — the main research task

- [x] Approve the overlapping scheme and 20-case pilot; complete the original active-category reviews for all pilot items in production. Original pilot artifacts remain historical records.
- [x] Activate **symbolic method and philological method** under `approved-2`, by subsequent author instruction. The earlier provisional/all-unassessed policy is superseded; no further general approval is needed.
- [x] Add full own-leaf reviews for **29 additional items**: 24 accepted assistant leaves, two Girard leaves from the specified commit and the three resolved dataset-agent cases.
- [ ] Review the **555 matched/corrected leaves not yet started**. An accepted source identity is not a completed semantic review.
- [x] Complete the two newly activated methods for all **146 previously partial reviews**, after fresh inspection of each own witness and verification of its recorded image hash. The Lomazzo image was refetched byte-for-byte; no prior broad marker was converted into a method decision. Superseded unassessed decisions are retained in `method_completion_2026-11-21.json`.
- [ ] Complete classification coverage: **203 items now cover all 23 active categories**, allowing explicit uncertainty; no started review is partial. **555 of 758 eligible leaves remain unstarted**. The other **84 retained items** remain outside matched/corrected evidence scope.
- [ ] Reassess retained historical lexical categories and the recovered eight-way heuristic. Their source rules and 78 assignments explain earlier results but are not a completed human assessment. The item-level replay disagreements are leads, not the entire review population.
- [ ] Link final positive interpretations to supporting wording, record witness/transcription hashes, and keep explicit absence, uncertainty and unassessed values distinct. Use image-only locators where wording is not in the transcription; do not invent offsets.

The production record is `dataset/scripts/inputs/semantic_review.json`; operational definitions are in `approved_classification_scheme.json`. The reproducible queue is `dataset/review/semantic_coverage.json`. `semantic_followup.json` records specific boundaries, including the cropped `Cambridge_1703` imprint: no whole-leaf negatives have been assigned to that incomplete witness.

Current rules retain these distinctions:

- Explicit Euclid identity versus generic geometry/elements; primary work, named component, foundational reference and polemical reference remain distinct.
- Translation action versus bilingual presentation; commentary, explanation, demonstrations, additions and correction are independent claims.
- Brevity versus selection; ease versus general benefit versus a named practical application.
- Intended audience/institutional user versus a contributor’s credential, employment or affiliation; dedication does not establish subsidy.
- Jesuit affiliation requires explicit Society of Jesus wording; other religious credentials, privileges and bookseller signs are separate.
- Philological method requires an identifiable textual-critical operation; restoration rhetoric, named exemplars or source citations alone do not always establish that procedure.
- Symbolic method requires an explicit connection of signs/symbols or algebraic procedures to exposition, solution or proof. Listing algebraic contents alone is insufficient.

The current method review is purposive: **203 inspected items**, with symbolic method **4 yes / 198 no / 1 uncertain**, and philological method **4 yes / 195 no / 4 uncertain**. Explicit yes/no denominators are **202** and **199**, respectively. The other **639 retained items** are unassessed for each method (555 eligible leaves plus 84 outside the accepted-source scope). These are not corpus prevalence estimates. The initial 28-item pass remains documented in `method_activation.json`; the new readings do not rewrite its historical checkpoint. New positives include Girard’s equation-solving (`136K7I`), geometric problems solved *per Algebram* (`Leiden_1615`), and Dechales/Varcin’s correction from the author’s manuscripts (`Lyon_1690`). Amsterdam 1662’s appended mathematical names/characters remain explicitly uncertain for symbolic method.

Reyher (`Kiel_and_Leipzig_1699`) and Moore (`London_1680–81`) are symbolic positives. `Basel_1546a` supports manuscript-aided correction; `Cologne_1607` and `Cologne_1627` support exemplar-collation claims without an inferred manuscript source. `Basel_1570`, `London_1620`, `6PMNRZ` and `Venice_1569` retain explicit philological uncertainty. The engraved `EVCLID` on `6PMNRZ` supports its corrected name decision, while the advertised relationship remains uncertain. Full wording, qualifications and superseded decisions are in `method_activation.json` and `semantic_review.json`.

## 4. Finish retained people and geographical relationships

- [x] Record 24 advertised person-role relationships across 21 items and 22 visual inclusion rationales, with wording/offsets and source provenance. These distinguish method originators, presenters, translators, editors and source authors.
- [ ] Check remaining person identification, duplicate names, joint adapters and actual roles. A split name string or repeated metadata label does not establish authority identity or intellectual lineage. Generic `Michael`, Tancke and Melanchthon associations for `4ZSED7` have not been silently equated with the printed Psellus/Meurer attribution.
- [ ] Check place identification. If regional categories are retained, define the scheme and assign places explicitly; no regional classification is currently inferred.

VIAF/Wikipedia links are optional enrichment. Omit unused optional resources rather than treating their emptiness as an automatic research obligation. Printing-place normalization retains Firenze → Florence and Louvain → Leuven, with source wording preserved.

## 5. Prepare the release

- [x] Rebuild and validate after source-queue resolution and the classification pass: dataset schemas/keys, author corrections, foreign keys, exact evidence offsets, media rights/hashes, curated memberships, original pilot records, metadata and semantic coverage audits, and CSV-derived analysis passed. `python3 scripts/check_base_keys.py` also passed.
- [ ] Finish substantive source and classification work above and revisit the deferred metadata/inclusion decisions before release; the current successful checks do not mean the research is complete.
- [ ] Bring README, codebook, schemas, provenance and release status into agreement with the final data. Refresh numbers after substantive changes rather than copying earlier checkpoint totals.
- [ ] Finalize contributor/citation metadata and release version. A Zenodo DOI can be added during deposit and is not required to finish locally.
- [ ] Run a final isolated standalone rebuild and compare outputs after the final substantive changes. The current source/classification checkpoint reproduced all 21 checked outputs byte-for-byte in an isolated standalone rebuild (15 CSVs, package, codebook, two input audits and two coverage/metadata audits). Results and hashes are in `dataset/review/source_queue_2026-11-21/validation.json`. The earlier post-commit 19-output check remains in `dataset/review/upstream_assistant_675d6cd/validation.json`; older checkpoint results remain in `dataset/review/validation.json`.
- [ ] Exclude development `review/` material and this working document from the deposit unless explicitly promoted. Third-party image/transcription rights remain distinct from CC BY 4.0 research contributions; scripts use MIT.

From the repository root, use `python3 scripts/check_base_keys.py`. From `dataset/`, use `python3 scripts/build_dataset.py`, `python3 scripts/validate_dataset.py`, `python3 scripts/validate_review.py`, `python3 scripts/audit_metadata.py`, `python3 scripts/audit_semantic_coverage.py`, and `python3 scripts/reproduce_paper_numbers.py`. The CSV-derived analysis does not edit the manuscript. A full historical-report rebuild, when applicable, is `python3 scripts/rebuild_report.py` from the repository root; it does not rebuild the retained raw-to-matrix joins.

## Outside this checklist

Manuscript prose, percentages, tables, graphs, footnotes, figures and bibliography are a separate task. Preserve the October draft conversion and its bibliographic discrepancies as historical sources. The manuscript will follow the completed dataset. No manuscript changes were made while incorporating these assistant findings or updating this checklist.
