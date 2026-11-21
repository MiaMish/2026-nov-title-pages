# Dataset completion checklist

Working document only; exclude it from the Zenodo deposit.

The aim is a trustworthy dataset grounded in the sources. Historical counts, old classification assignments and manuscript statements are not targets to preserve. Recovered analyses are useful leads and provenance. We may replace their rules, results or memberships when the evidence warrants it. Manuscript reconciliation is a later, separate task.

## 1. Establish the source evidence — source-comparison pass completed

Completed on 21 November 2026:

- Recorded an explicit outcome for every one of the 845 items: 710 matched, 20 corrected, 37 conflicting, 60 without a usable local image, 16 without usable transcription, and two bibliographic-only records without a separate title page.
- Compared available images visually for title/work identity, distinctive content and attribution, and available imprint. Used contact sheets for the first comparison and individual images for exceptions. This is **not a completed letter-by-letter diplomatic proofread**, and textual agreement does not reconstruct the original physical copy used for an imported transcription. OCR scores were only triage.
- Applied 20 source-based corrections. These remove appended English translations, catalogue/editorial sentences and ownership inscriptions mistakenly read as printed text; correct clear date/attribution errors; correct Cataldi's advertised geometric/algebraic content; and restrict Mainz_1611_1612 and Venice_1603 to the inspected general/volume-one title. Mainz retains the author's 1611 item date, while its inspected general title explicitly says 1612.
- Recorded the systematic mismatch between numbered ustc item keys and local image filenames. Did not transfer image permissions between witnesses or infer physical-copy origin from matching words. Only 25 inspected matching images with recorded permission remain bundled.
- Applied the author's Venice_1482 decision: retain bibliography, exclude the opening Book I heading, definitions, diagrams and colophon from title-page analysis. s.l_1650 also remains bibliographic only. bib-174's handwritten substitute is approved, but its wording remains unavailable.
- Recovered seven previously missing readings (Venice_1491, 4ZSED7, MM0YD0, Venice_1647, 2BRI1Z, bib-90 and WNYVAP). Detailed witness/method/rights records remain in source_evidence.json. Venice_1491 retains the supplied Internet Archive Boston witness and author-selected year, with its undated leaf/catalogue-1492 qualification explicit.
- Withheld all 37 unresolved conflict texts, two question-mark placeholders and the other unavailable title texts from exported title-page segmentation and semantic classification. Original imports remain unchanged in research_inputs.json. The package has 790 usable transcription files; missing assignments mean unassessed, not negative.
- Rebuilt exact segment offsets and lexical evidence links after corrections. Semantic interpretation remains unverified; a literal match is not a semantic review.

The complete item-level record is `dataset/scripts/inputs/source_comparison.json`, with inspected filenames/hashes, corrections and qualifications; the CSV exposes source_comparison_status. No generic verification task is being handed back to the author.

Specific evidence gaps remaining:

- [ ] Resolve the 37 conflicting source associations below by locating the correct work/printing/volume/title leaf or independently establishing the catalogue error. They are already withheld safely; a superficially similar printing is not a replacement.
- [ ] Obtain an identified title-page image for the 60 no_local_image records if their imported texts are to be visually verified. These texts remain explicitly unverified; the complete list is available by filtering title_pages.csv.
- [ ] Recover 16 unavailable/placeholder texts where possible. Fourteen are 136K7I, 5ZF83O, 66HH5T, 70Q8M8, 77RUJE, DDUZGF, E7J0Y4, HFRLRC, OT231L, UOH868, V3JZK3, VQDBOK, ZNLALU and bib-174. Frankfurt_1506 and Vicenza_1491 contain only question-mark placeholders. No-title-page records are not missing-text recovery tasks.
- [ ] Review semantic categories and remaining ambiguous/unmatched extracted phrases in section 3. Source identity comparison does not finish interpretation.

### Assigned responsibilities — author decision, 21 November 2026

The human research assistant is responsible for both of the following tasks, and may use her own agent to help:

1. Resolve **all 37 records** in “Conflicting source records withheld from analysis” below.
2. Recover the **16 unavailable/placeholder texts** listed above, where possible.

These two lists define her assignment. They include both straightforward recovery and cases requiring bibliographic interpretation; the agent working on the rest of the dataset should leave these cases with her unless the author reassigns them. The 60 records without a usable local image are outside this assignment and remain in the dataset agent's source-recovery queue.

For each assigned case, record the item key, exact source/copy URL or shelfmark, title-leaf image/page reference, proposed transcription or metadata correction, and supporting evidence. Explicitly report an unavailable source, a publication without a title page, or an unresolved identity rather than substituting a similar-looking printing. Unresolved records remain withheld or explicitly incomplete; finding every missing source is not assumed possible.

The dataset agent remains responsible for the other work in this checklist, incorporating the assistant's findings with provenance and validation, and asking the author focused questions about any remaining ambiguities. Independent checking of the 20 applied transcription corrections is useful optional quality control, but is not part of the assistant's assigned scope.

### Conflicting source records withheld from analysis

| Item | Observed discrepancy |
|---|---|
| `144JC3` | Title, dedication and imprint agree with transcription, dated 1587; frozen item year is 1586. Printing/year identity needs resolution. |
| `1496` | The imported title is only a question-mark placeholder; the image has the printed contents-title In hoc opere contenta / Arithmetica decem libris demonstrata / Musica libris demonstrata quattuor / Epitome ... Boetii / Rithmimachie .... Placeholder is not a transcription. |
| `8DP4C1` | Image is the 1620 Cataldi title (M. DC. XX), not evidence of the catalogued 1613 item. The imported text includes an English translation not printed on the page. No usable verified transcription for this item. |
| `ABSZLW` | Item metadata identifies Faulhaber on perspective; both image and transcription instead concern Der Niederländischen Historien Dritter Theil (Amsterdam, Janson, 1630). Wrong work, not just OCR error. Imported title-page evidence quarantined. |
| `Amsterdam_1652` | Image is Aristides Quintilianus De musica, volumen II, within the Meibom collection. Imported transcription instead gives the general Antiquae musicae auctores septem title. A volume-component title does not verify the general title. |
| `Bamberg_1677` | Image is Schott Cursus mathematicus, Herbi(poli), 1661; imported transcription claims Bamberg, Martin Schönwetter, 1677. Same work, different printing/imprint; association rejected. |
| `Cambridge_1665` | Only local image is a dedication to Nicolas Fouquet, not a title page or evidence of the Cambridge 1665 imprint. Retain the access link as an unverified lead. |
| `Cologne_1612` | Image and imported imprint read M.D.CXI (1611), while bibliographic item year is 1612. Copy/year identity remains uncertain. |
| `Frankfurt_1654` | Image is the title of Euclidis posteriores libri IX, whereas imported title identifies Elementorum libri XV and combines two volumes. Component title does not verify that imported primary-title text. |
| `GDC2CP` | The image is Grandi/Andreini, Florence, MDCCXLVII (1747), outside the corpus period; it is not Archimedes/Rivault, Paris 1615. Earlier working description as nineteenth-century is corrected here. |
| `GDIHEX` | Both local image and imported transcription are a modern edition of Sabbattini edited by Elena Povoledo (Carlo Bestetti, Rome), not the historical 1638 title page. Neither is valid title-page evidence for the retained item. |
| `Lyon_1674` | Image is tomus tertius; imported transcription describes tomus primus. Volume-specific title text is not verified by this leaf. |
| `Lyon_1690` | Image is tomus secundus; imported transcription describes tomus primus. Volume-specific title text is not verified by this leaf. |
| `MorisS-21-6` | Image is Questions harmoniques, Paris Villery 1634, identical to the image under MorisS-21-5. Imported transcription is Les Preuves de l’harmonie universelle / Questions curieuses, Paris Guenon 1634. Different printed titles and publishers; association rejected. |
| `MorisS-21-9` | Printed title-page date and transcription are 1639; retained item year is 1638. Work matches but printing/date association remains unresolved. |
| `MorisS-25-8` | Printed title-page date and transcription are 1658; retained item year is 1659. Work matches but printing/date association remains unresolved. |
| `MorisS-4-2` | Local image is the dedication to de Noyers, not the printed La Maniere universelle title page. It does not verify the imported title/imprint. |
| `Paris_1500` | Image advertises composition of the astronomical ring of Boni Latensis; imported transcription instead mentions Lili expositione / Iacobi Lefranc. Similar Sacrobosco title, but these clauses conflict; not accepted as the same title-page wording. |
| `Paris_1565a` | Image reads Le premier livre d’Archimede des choses egallement pesantes; imported transcription instead names Le livre d’Archimede des pois qui aussi est dict des choses tombantes en l’humide. Different Archimedean work; image does not verify imported title. |
| `Rome_1593` | Image is Possevino, Iudicium, Lyon, Buisson 1593; imported title is Bibliotheca selecta, Rome, Vatican press 1593. Wrong work and imprint. Both local alternatives were visually inspected and show the Lyon Iudicium, not Bibliotheca selecta. |
| `ZQIHYL` | Image is Epistola ad lectorem followed by main text, not a standalone title page. Printed preface date is 1529; retained item year 1531 cannot be verified from this leaf. |
| `bib-1` | Image is page 3, an opening heading followed by the author’s prologue, rather than a separate title page. Imported heading matches, but title-page witness remains unestablished. |
| `bib-102` | Image shows 1653, whereas imported transcription and item metadata say 1652. Work otherwise agrees; printing/year identity unresolved. |
| `bib-119` | Image and transcription date 1634, whereas retained item year is 1646. Work matches; printing association unresolved. |
| `bib-13` | Image and imported transcription date 1575, whereas retained item year is 1565. Work matches; printing association unresolved. |
| `bib-179` | Engraved plate dated 1628; metadata item date 1641 could reflect later use of the plate. Title text agrees, but the imprint of the 1641 item is not established by this plate. |
| `bib-198` | Image and imported transcription read 1673; retained item year is 1671. Printing/date association unresolved. |
| `bib-247` | Image is a table explaining numerical symbols and abbreviations, not a title page. Imported transcription matches that table; title-page text not established. |
| `bib-253` | Image and transcription imprint read 1585, while retained item year is 1583 (also the starting year of ephemerides coverage). Printing/date association requires bibliographic resolution. |
| `bib-269` | Local image and imported transcription show 1625; retained item year is 1652. Work matches, printing/date association unresolved. |
| `bib-273` | Local image and imported transcription show 1684; retained item year is 1685. Work matches, printing/date association unresolved. |
| `bib-50` | Image and imported transcription date 1577; retained item year is 1570. Work matches but printing/date association unresolved. |
| `bib-99` | Image and imported transcription date 1697; retained item year is 1679. Work matches but printing/date association unresolved. |
| `ustc-15` | Correct-work image and imported text say 1634; frozen bibliographic year is 1630. Copy/year identity unresolved. |
| `ustc-23` | Attached image is Malthus 1629 (now correctly associated with ustc-6), not Logocanon 1626. A matching Logocanon title has not yet been found locally. |
| `ustc-26` | Correct-work image and imported first-volume text say 1623; frozen metadata says 1627, possibly a multi-volume/issue distinction. Do not silently assign this 1623 leaf to the 1627 item. |
| `ustc-8` | Correct-work image and imported text say 1610; frozen bibliographic year is 1605. Copy/year identity unresolved. |

Access leads from the prior recovery pass remain useful: Gallica/Google for 136K7I; bib-174's catalogue note as a lead to its handwritten leaf, not a diplomatic transcription. UOH868 has a letterform plate rather than a full title page. Do not substitute the 1561 Forcadel for ZNLALU (1560), the 1626/1629 Girard for 5ZF83O (1627), or an earlier Mydorge for VQDBOK (1638).

Validation: schema/identifier/evidence/media checks, base-key checks and the CSV-derived dataset analysis passed after this pass. An isolated standalone rebuild reproduced all CSVs, the codebook, descriptor and audits byte-for-byte, and its validator passed. No manuscript changes are part of this work.

## 2. Finalize item metadata and inclusion

- [ ] Check the identifying metadata needed for the release: item identity, title, date, language, format and book coverage where known. Correct errors with a recorded source or author decision; distinguish unknown values from errors. The publication does not require every optional field to be filled.
- [ ] Give each retained item a clear reason for inclusion and an accurate Elements/other category. Euclid in Print membership is already recorded for tagged items; establish reasons for the remaining inclusions without assuming every untagged item is a catalogue exception.
- [ ] Make the analysis populations and related-item links consistent with the final records. Corpus changes are allowed; document them and remove unused dependent records. A related book need not be added merely because it is mentioned by an included item.

The approved date, language, place-name and item-category corrections are recorded in `dataset/scripts/inputs/curation.json`. The publication scope remains 1482–1705 unless the author deliberately changes it.

## 3. Produce defensible classifications — the main research task

- [ ] Review and, where necessary, replace the historical lexical rules with clear source-based category definitions. Separate explicit Euclid identity from generic geometry, translation from a language name, Jesuit affiliation from other religious wording, and audience from an adapter's credentials or patronage.
- [ ] Apply the final scheme to each assessed item's own title page. Recompute classifications rather than preserving representative-group decisions. The 39 disagreements across 21 items are a starting point for checking this problem, not the entire review population.
- [ ] Reassess the recovered eight-way typology and any retained narrow categories: brevity, restoration, symbolic/algebraic methods, institutional audience/affiliation and named-person references. Revise, merge or omit categories that cannot be defined and applied reliably; do not preserve an old count or force an old scheme.
- [ ] Link final positive interpretations to supporting passages, record the classification/review method, and distinguish explicit absence, uncertainty and unassessed cases. Define the assessed population for each category. An automated keyword trigger alone is not a completed semantic review.

Recovered material is in `dataset/scripts/inputs/recovered/`. `replay_audit.json` lists the 39 current disagreements. The recovered rules and 78 type assignments explain the old results, but do not certify their historical validity. We do not need to recover a lost old review trail before doing a new, documented assessment.

## 4. Finish the people and geographical relationships we retain

- [ ] Check person identification, duplicate names, joint adapters and their actual roles. Define adapter groups consistently if publishing them; do not equate a name split or identical metadata string with an established historical lineage.
- [ ] Check place identification and, if retaining regional categories, define the regions and assign places consistently. Allow multiple memberships only within explicitly named geographical schemes.

Authority links such as VIAF/Wikipedia are optional enrichment, not a requirement for every person. We do not need to recreate the old geographical profiles or their totals. Omit unused classifications or optional empty resources rather than treating them as unfinished research obligations.

## 5. Prepare the release

- [ ] Bring the README, codebook, schemas and provenance into agreement with the final data and methods. Remove provisional material from the final research outputs or label it accurately if it has a useful documented purpose.
- [ ] Finalize contributor/citation metadata and the release version. A Zenodo DOI is not required to finish the local dataset; it can be added during deposit.
- [ ] Run validation and a standalone rebuild after the final substantive changes. Check identifiers, foreign keys, evidence links, missing-value meanings, rights and reproducibility; then update completion status and exclude this working document from the deposit.

## Already established

The directory structure, item terminology, licence split (CC BY 4.0 for research contributions; MIT for code), initial source imports, permitted-image copying, historical recovery and validation scripts are in place. Author-approved corrections have been applied. Current structural checks and standalone reproduction pass. Remaining work is chiefly evidential and interpretive, not recovering old numerical results.

## Outside this checklist

Updating manuscript prose, percentages, tables, graphs, footnotes, figure selections and bibliography is separate. Historical citation-count reconciliation and the three references to books outside the dataset are not release blockers. The manuscript will follow the completed dataset.
