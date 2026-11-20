# Bibliography completion queue

Updated 20 November 2026 after the Zotero pass and matching against the frozen `data/metadata/` snapshot. All 178 citation keys are retained. This pass matched 83 historical citation keys to snapshot records, enriched 56 formerly titleless records (55 now have identifying titles; Tacquet 1665 still lacks one), and added 13 USTC identifiers. No live metadata or corpus memberships were changed.

USTC numbers are stored as `eprint` with `eprinttype = {ustc}` and printed as “USTC 123456” after the imprint in the bibliography and first full footnote. The guide requires USTC references for books before 1701; it does not prescribe a particular label or punctuation. Empty and dash values in the snapshot do not establish that a book has no USTC record. No catalogue search was performed.

Each matched entry has a source comment naming its metadata key. Existing fuller Zotero descriptions were retained; missing fields were supplemented, including printers from `title_page.csv/publisher_in_imprint` where the main metadata publisher field was blank. Newly supplied titles use the identifying metadata short title or title-page designation, with typographic whitespace and capitalisation normalised; these are not claimed as complete transcriptions. The metadata identifies François de Foix-Candale as one adapter, correcting the inherited two-person split in the matched 1566 and 1578 entries. The two Clavius 1629 keys and two Dasypodius/Herlin 1566 keys refer to the same respective snapshot records; keys were preserved rather than merged.

The unsuffixed `dechales1700` is identified by the existing segmentation figure, `images/image1.png`: its imprint reads Oxford, printed by L. L. for M. Gillyflower and W. Freeman, 1700, third edition. This supplements the `Oxford_London_1700` snapshot record. It does not establish the meanings of the separate 1700a/b keys.

## Remaining explicit gaps

The table below reflects the current `annote` fields, including unresolved scholarship outside the scope of this historical-edition pass. Other matched editions lack USTC values in the snapshot; those still require catalogue work before submission.

| Key | Current source gap |
|---|---|
| `bertram2021` | INCOMPLETE: Volume editor(s) absent from the supplied Zotero record. |
| `haake2020` | INCOMPLETE: Volume editor(s) absent from the supplied Zotero record. |
| `larminie2011` | INCOMPLETE: Zotero record trim_exile_2011 attributes this chapter to David J. B. Trim; existing bibliography attributes it to Vivienne Larminie. Authorship and editor conflict require verification; existing metadata retained. |
| `mouren2014` | INCOMPLETE: Page conflict: existing range 158--172; Zotero gives p. 156. Existing range retained pending verification. |
| `omalley2005` | INCOMPLETE: Year conflict: working bibliography has 2005; Zotero record has 2006. Existing year retained pending verification. |
| `raynaud2015` | INCOMPLETE: Volume editor(s) absent from the supplied Zotero record. |
| `syrovy2020` | INCOMPLETE: Year conflict: working bibliography has 2020; Zotero record has 2019. Existing year retained pending verification. |
| `trim2011` | INCOMPLETE: Place of publication absent from the supplied Zotero record. Volume editor(s) absent from the supplied Zotero record. Chapter page range absent from the supplied Zotero record. |
| `dasypodius1570a` | INCOMPLETE: Strasbourg_1570 (Book I) or Strasbourg_1570a (propositions); manuscript suffix a is not an established metadata-key mapping. |
| `dasypodius1599` | INCOMPLETE: The frozen metadata marks the attribution to Conrad Dasypodius as tentative (question mark). |
| `rommevaux-et-al2012` | INCOMPLETE: Export has the coauthored Pluralite de l'algebre a la renaissance (charrier-spiesser_pluralite_2012) and the single-author Christoph Clavius chapter (rommevaux_christoph_2012); neither can be confidently identified from this short citation. |
| `heath1908` | INCOMPLETE: No confident matching edition/work found in the supplied Zotero export. Original short citation retained; full bibliographic details require verification. |
| `hoyrup2023` | INCOMPLETE: Export incorrectly includes a university affiliation as a coauthor; retained the named scholar only. Export date is 2023 but DOI contains 2021; publication year requires verification. |
| `syrovy2019` | INCOMPLETE: Place of publication absent from the supplied Zotero record. |
| `de-meynier1652` | INCOMPLETE: publisher absent from frozen metadata. |
| `wardhaugh-et-al2000` | INCOMPLETE: Likely related to wardhaugh_euclid_2020, Euclid in print, 1482--1703, but the draft says 2000; not assigned without resolving the year. |
| `genette-and-crampe1998` | INCOMPLETE: Export has genette_structure_1988, Structure and Functions of the Title in Literature (1988); the draft says 1998. Match/year unresolved. |
| `febvre-and-martin1997` | INCOMPLETE: Place of publication absent from the supplied Zotero record. |
| `commandino-and-spacciuoli1619a` | INCOMPLETE: Pesaro_1619 (Latin) or Pesaro_1619a (Italian); manuscript suffix a is not an established metadata-key mapping. |
| `commandino-and-spacciuoli1619b` | INCOMPLETE: Pesaro_1619 (Latin) or Pesaro_1619a (Italian); manuscript suffix b is not an established metadata-key mapping. |
| `forcadel1565` | INCOMPLETE: Snapshot rows Paris_1565 and Paris_1565a both describe Books VII--IX, while the Zotero export also supplies Les neuf premiers livres. Intended work/issue remains unverified. |
| `dasypodius1564a` | INCOMPLETE: Strasbourg_1564 (Book I), Strasbourg_1564a (Book II), or Strasbourg_1564b (remaining propositions); manuscript key does not establish the intended item. |
| `dasypodius1564b` | INCOMPLETE: Strasbourg_1564 (Book I), Strasbourg_1564a (Book II), or Strasbourg_1564b (remaining propositions); manuscript key does not establish the intended item. |
| `dasypodius1564c` | INCOMPLETE: Strasbourg_1564 (Book I), Strasbourg_1564a (Book II), or Strasbourg_1564b (remaining propositions); manuscript key does not establish the intended item. |
| `omalley-et-al2006` | INCOMPLETE: Place of publication absent from the supplied Zotero record. |
| `dechales1690a` | INCOMPLETE: Paris_1690 (Elements) or Lyon_1690 (Cursus); manuscript suffix a is unmapped. Lausanne_1690 is not in the frozen snapshot. |
| `dechales1690b` | INCOMPLETE: Paris_1690 (Elements) or Lyon_1690 (Cursus); manuscript suffix b is unmapped. Lausanne_1690 is not in the frozen snapshot. |
| `dechales1700a` | INCOMPLETE: Oxford_London_1700, Amsterdam_1700, or bib-54 (Paris); manuscript suffix a is unmapped. |
| `dechales1700b` | INCOMPLETE: Oxford_London_1700, Amsterdam_1700, or bib-54 (Paris); manuscript suffix b is unmapped. |
| `de-foix-and-de-candalle1602a` | INCOMPLETE: Cologne_1602 or Paris_1602; manuscript suffix a is unmapped. Metadata identifies one adapter, Francois de Foix-Candale, rather than two coauthors. |
| `de-foix-and-de-candalle1602b` | INCOMPLETE: Cologne_1602 or Paris_1602; manuscript suffix b is unmapped. Metadata identifies one adapter, Francois de Foix-Candale, rather than two coauthors. |
| `cifoletti2019` | INCOMPLETE: No confident matching edition/work found in the supplied Zotero export. Original short citation retained; full bibliographic details require verification. |
| `vitrac2006` | INCOMPLETE: Export has vitrac_classifications_2005, Les classifications des sciences mathematiques en Grece ancienne (2005); the draft says 2006. Match/year unresolved. |
| `dasypodius1564` | INCOMPLETE: Strasbourg_1564 (Book I), Strasbourg_1564a (Book II), or Strasbourg_1564b (remaining propositions); manuscript key does not establish the intended item. |
| `ozanam1697` | INCOMPLETE: Amsterdam_1697 (George Gallet) or Paris_1697 (Jean Jombert); manuscript does not establish the printing place. |
| `tacquet1665` | INCOMPLETE: Neither a short title nor a title-page record is available for Antwerp 1665 in the frozen metadata. Title still requires verification. |
