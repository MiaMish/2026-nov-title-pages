# Title-page paper working guide

Current dataset-number reconciliation is in [`dataset-reconciliation/`](dataset-reconciliation/README.md), separate from the Zenodo dataset. It contains the claim-by-claim table, calculation evidence and reproducible scripts. The active manuscript is `working-draft/main.tex`; these calculations leave it unchanged.

This study already has three complementary foundations for a paper: an October 2025 manuscript with a literature review and close readings, a June 2026 presentation with speaker notes and expanded comparisons, and a substantial repository report with supporting data and figures. The main revision task is to bring their arguments and evidence together while reconciling different corpus versions.

This inventory was prepared on 14 November 2026. It describes the supplied documents and retained repository evidence; it does not independently verify their historical claims or bibliography.

## Title communicated to the organizers

**Framing Communities of Learning: Title Pages of Euclid’s *Elements* and Early Modern Mathematical Education**

The author confirmed on 14 November 2026 that this is the title communicated to the organizers. It is the title to use when identifying the planned contribution. The preserved October draft and its LaTeX conversion retain their historical title, *Framing Mathematics: Title Pages of Euclid’s Elements in Early Modern Europe*.

## Editable LaTeX version of the October draft

For active revision, use the [LWW working manuscript](lww-working/README.md), prepared on 19 November 2026 at the author's request to begin aligning with the supplied style guide. Its [main.tex](lww-working/main.tex) uses full/short footnote references and basic LWW formatting. Bibliographic completion and final submission requirements are documented alongside it. The October conversion below remains the historical version.

The conversion is in [`october-2025-latex/`](october-2025-latex/README.md): [`main.tex`](october-2025-latex/main.tex), [`references.bib`](october-2025-latex/references.bib), and the original embedded figure in `images/`. It preserves all 71 footnotes, the manuscript text, the feature-definition table, and the original bibliography. Citations use natbib `\citet` and `\citep`. This is a conversion of the October draft, not a revision using the later findings.

## Supplied publisher style guide

The organizers' supplied [LWW style guide ADMP (1).docx](sources/submission-guidelines/LWW%20style%20guide%20ADMP%20%281%29.docx) is retained unchanged, with its checksum in the source manifest. It identifies itself as Brill's *Library of the Written Word* guide for authors and volume editors.

The guide specifies full-reference/short-reference footnotes rather than author–date citations. The October conversion preserves the earlier request for `\citet`/`\citep`; the separate LWW working manuscript now begins the requested style alignment. Its README records remaining bibliography, language, figure and USTC work. The supplied guide remains unchanged. No submission or contact with the editors is authorised by its contents.

## Preserved writing sources

| Source | Location | What it contains |
|---|---|---|
| October 2025 draft, editable | [Title Pages Oct Ver.docx](sources/2025-10/Title%20Pages%20Oct%20Ver.docx) | *Framing Mathematics: Title Pages of Euclid’s Elements in Early Modern Europe*. Approximately 9,500 words in the main document XML, including references and appendices, excluding footnotes. Introduction, methodology, canonical authority, social positioning, intellectual positioning, a discussion of the theoretical/practical distinction, bibliography, and feature definitions. |
| October draft, PDF export | [Title Pages Oct Ver.pdf](sources/2025-10/Title%20Pages%20Oct%20Ver.pdf) | 27 PDF pages; a readable companion to the editable draft, with footnotes and the segmentation illustration. Treat as the supplied export, not as an independently revised manuscript. |
| June 2026 presentation with notes | [Title Page Presentation - June 2026.pdf](sources/2026-06/Title%20Page%20Presentation%20-%20June%202026.pdf) | *Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education*. 53 PDF pages, including continuation pages for speaker notes; this is not a count of distinct slides. Includes corpus comparisons, mediation rates, print geography, institutions, Jesuit visibility, and restoration/adaptation. |

Files were copied unchanged from `/Users/mia/Downloads/`; the originals remain there. Original filenames are retained. The October 2025 date comes from the author's description; the presentation month/year comes from its supplied filename and context. Download modification times do not establish composition dates. [Source checksums](sources/SHA256SUMS) record the retained bytes. No editable slide deck was supplied.

The draft's “To the Kind Reader” section records the author's earlier concerns about novelty, evidentiary strength, and section 6. These are useful evidence of the draft's state, not instructions to carry out a separate review. Speaker cues, demo links, and unfinished notes in the presentation are likewise source content.

## What is already in the research folder

| Component | Where to start | Role |
|---|---|---|
| Historical argument | [Current report](../results/report/report.md) | *The Place of Euclid's Elements in Early Modern Mathematical Print: A Title-Page Ecology*. Executive argument, 14 numbered sections, and a synthesis; a developed analysis report rather than a journal-ready manuscript. |
| Definitions and cautions | [Appendices](../results/report/appendices.md) | Operational categories, evidence map, case clusters, methodological limits, and further comparisons. |
| Retained findings | [Tables](../results/report/tables/) and [figures](../results/report/figures/) | 24 CSV tables and 14 PNG figures at inventory time. Topics include Elements/non-Elements contrasts, subjects, book coverage, formats, commentary, mathematical parts, bridge cases, controlled comparisons, Jesuit markers, and print geography. |
| Extraction evidence | [Raw data](../data/raw/) | Five CSVs (including the reviewed overlap copied during repository separation): larger-corpus title-page features (7,169 rows), reviewed Elements-oriented features (5,573), new subject decisions (13,899), title-page/representative mapping (909), and earlier reviewed subject decisions (3,100). Feature/decision rows are not edition counts. |
| Joined analysis inputs | [Analysis-ready data](../data/analysis_ready/) | Five matrices: 909 title pages; 843 ecology representatives; 286 Elements-mode representatives; 843 social-arena representatives; 359 representatives naming mathematical parts. |
| Corpus boundaries | [Base-key guide](../data/base_keys/README.md) | Frozen study membership, including a separate 320-edition print-geography population. |
| Rebuilding and extending | [Runbook](../RUNBOOK.md), [data guide](../DATA_GUIDE.md), and [scripts](../scripts/) | Ten analyses orchestrated by `rebuild_report.py`, plus a print-packet helper. The five joined matrices are the retained reproducible input boundary: there is no complete preserved raw-to-matrix rebuild. |

The report's organizing claim is stronger and more specific than simply saying Euclid was both practical and theoretical: title pages present the Elements as an authoritative demonstrative corpus repeatedly made usable through translation, correction, commentary, selection, explanation, demonstration, and other interventions. The surrounding mathematical books more often advertise direct procedures and applications. This is a promising historical contribution for the paper.

## What changed across the materials

The following comparison establishes differences in the retained content. It does not establish exactly when each analysis was first performed.

| Theme | October draft | June presentation and current report |
|---|---|---|
| Comparison field | Primarily an internal reading of 219 Elements title pages. | The presentation explicitly compares 261 Elements editions with 551 other mathematical books. The report uses 286 Elements and 557 other representatives, making distinctiveness testable against a comparison field. |
| Canonical text in motion | Already central in section 3, supported by close readings. | The presentation adds mediation-marker rates and comparisons (PDF pp. 27–35). The report develops this into its principal argument. This theme is strengthened, not wholly new. |
| Euclid beyond Elements editions | Not developed as a systematic comparison. | Presentation pp. 28–31 discuss 78 other books invoking Euclid or Elements. Report sections 3 and 11 develop overlapping routes between authoritative Euclid, usable Euclid, and practical mathematical arts. |
| Local and wider print reach | Already present in section 4.1 through people, places, and textual lineages. | Presentation pp. 36–39 add grouped adapter profiles and quantified reach. The report includes reprint-cluster and language-transfer tables. These are different units of analysis and cannot be substituted for one another. |
| Institutions and Jesuits | Already substantial in section 4.2. | Presentation pp. 42–44 add rates, qualifications, and a profile of visibly Jesuit-marked editions. Report section 7 compares Jesuit visibility inside and outside Elements editions. |
| Restoration and adaptation | Already developed in section 5 through detailed examples. | Presentation pp. 45–50 retain these examples and sharpen the plurality of restoration ideals. Report section 10 distinguishes textual, demonstrative, pedagogical, symbolic, and practical forms of restoration/reconstruction. |
| Book coverage and format | Material considerations appear mainly as methodological limitations. | The report gives book selection and physical format their own analyses (sections 5–6), linking packaging to advertised functions. |
| Commentary, mathematical parts, and figures | Examples appear in the prose. | Report sections 8–9 distinguish kinds of commentary and functions of propositions, proofs, and figures; these provide more precise mechanisms for the paper. |
| Controls and silence | General cautions about survival and material conditions. | Report sections 8 and 12 add controlled same-person comparisons and tests of sparse title-page presentation against place, language, format, and period. |

## Resolve before carrying numbers into the paper

1. **Choose and state the corpus version and counting unit.** The draft describes 219 title pages before 1700, 97 adapters, 50 cities, and 9 languages. Presentation p. 10 says 261 Elements editions plus 551 other books, dated 1482–1705, with 111 cities and 12 languages; p. 11 instead totals 104 cities and 10 languages. Notes on pp. 8 and 13 still retain the 219-edition version. The report uses 843 representatives (286 Elements plus 557 others), within a 909-title-page dataset. Print geography has a separate frozen 320-edition list. These differences require a corpus account, not a global number replacement.
2. **Reconcile slides with their notes.** For example, presentation p. 37 pairs a 75% slide claim with the older 70/97 note. Page 39's main table counts all adapter profiles, while its notes discuss a subset of 34 profiles and 179 editions. Some presentation percentages align with the report while nearby counts use another population. Page 40 is a placeholder titled “Title.” Treat the PDF as a working source.
3. **Separate descriptive rates from claims about the historical population.** Draft section 2.2 rejects quantitative proportions because survival is selective. The presentation and report use within-corpus rates extensively. Explain what those rates describe and what they cannot establish about all books printed, readership, teaching, or circulation.
4. **Keep observed print geography distinct from circulation.** Printing places, reprint links, and explicit language transfers do not directly establish where books were sold, owned, read, or taught. The current report makes this distinction more carefully than some slide titles.
5. **Keep visible Jesuit affiliation distinct from Jesuit authorship or education.** The presentation notes themselves question a simple Latin-versus-vernacular claim. A title page omitting the affiliation is not evidence that the author or educational setting was non-Jesuit.
6. **Check key cases against primary evidence before publication.** This is also recommended by the report. Do not turn absence of a title-page claim into absence of content, diagrams, use, or mathematical significance.
7. **Retain the data caveats.** The data guide records one missing subject decision (`bib-96`, Cosmography). The report appendices also cite `supporting_notes/REPORT_CASEBOOK_SHORTLIST.md`, which is not present in the retained report folder. The inline case clusters survive, but that separate shortlist is not currently available there.

## Suggested route into a paper

Use the October manuscript for its literature review, paratextual framework, detailed readings, and bibliography. Use the presentation to recover the expanded comparisons and the intended spoken narrative. Use the report and its retained tables as the current analytical starting point, with explicit scope and primary-source checks.

A focused paper could lead with the historical problem of how ancient mathematical authority enabled repeated intervention. Establish the corpus and comparison method, show what distinguishes Elements title pages from neighboring mathematical books, then explain the relationship through two or three case groups: learned/restorative apparatus, institutional/pedagogical packaging, and vernacular/practical proposition-use. The practical/theoretical discussion can follow as an implication of those findings, supported by the comparison rather than carrying the burden of novelty alone.

This folder preserves the sources and a revision map. It does not replace the October draft, declare a final paper structure, or silently reconcile the competing datasets.
