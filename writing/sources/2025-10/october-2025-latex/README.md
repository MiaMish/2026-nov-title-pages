# October 2025 draft in LaTeX

This is an editable conversion of [the preserved October DOCX](../sources/2025-10/Title%20Pages%20Oct%20Ver.docx), prepared on 14 November 2026. It retains the October title and argument, including “To the Kind Reader,” the abstract, sections 1–7, appendices A–C, and the original bibliography. It does not incorporate the June presentation or the later analytical report. The [writing guide](../README.md) records the title communicated to the organizers.

## Files

- [`main.tex`](main.tex): complete manuscript, 71 footnotes, feature-definition table, figure caption, and natbib citation commands.
- [`references.bib`](references.bib): the 61 original full bibliography entries, plus 117 minimal entries for source citations without full bibliography records.
- [`images/image1.png`](images/image1.png): the figure extracted unchanged from the DOCX; required to compile the manuscript with its original illustration.

## Compile

Open this directory in the Codex LaTeX editor, or run a standard BibTeX sequence from this directory:

```sh
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The project uses `article`, `natbib`, and `plainnat`. Narrative references use `\citet`, parenthetical references use `\citep`, and cited page locators use their optional arguments. The bibliography explicitly retains all 61 entries from the original reference list, including entries not cited in the surviving prose. The original generated Word table of contents is replaced by a LaTeX table of contents.

The publisher guide is preserved separately in [submission guidelines](../sources/submission-guidelines/). Its full-reference/short-reference requirement has not been applied: the author requested natbib author–date citations for this working conversion. Page layout is deliberately simple.

## Bibliography completeness

The source draft cites many early printed editions only by adapter and year. It also cites some secondary works that are absent from its reference list. These have usable `@misc` keys with the author wording and year supplied by the draft, but no invented title, publisher, or other metadata. Each is marked `INCOMPLETE` in the `annote` field. Of these 117 short records, 101 concern pre-1800 items and 16 concern later scholarship or conflicting citation years. They compile and resolve, but require bibliographic completion before publication. Their printed entries are correspondingly brief.

Every original full bibliography entry is also retained verbatim in a `% Source:` comment beside its structured BibTeX record. Existing source inconsistencies are preserved for editorial review rather than silently corrected. In particular:

| Citation in the draft | Reference-list issue |
|---|---|
| Wardhaugh et al. 2000 | The supplied catalogue entry is dated 2020. |
| Genette and Crampé 1998 | The supplied article entry is dated 1988. |
| Febvre and Martin 1997 | The supplied book entry is dated 1976. |
| O’Malley et al. 2006 | The supplied edited-volume entry is dated 2005. |
| Syrovy 2019 | The supplied chapter entry is dated 2020. |
| Cifoletti 2019 | The reference list contains Cifoletti 1999; whether it is the intended work needs checking. |
| Vitrac 2006 | The supplied article entry is dated 2005. |
| Trim 2011 and Larminie 2011 | The source assigns the same chapter title to two different authors; both supplied entries are retained. |

Other secondary citations lacking full entries are Corry 2013, Rommevaux et al. 2001 and 2012, De Young 2005, Heath 1908, Malet 2006, Høyrup 2023 and 2024, and Valleriani 2017. Variant source spellings, including “Le Tennur” and “le Tenneur,” remain distinguishable. Disambiguating letters in early-edition dates are retained as supplied; their correspondence with catalogue records still needs checking.

## Conversion checks

- All 71 DOCX footnote anchors are present in their original order. Non-citation wording in each converted footnote was compared with the corresponding DOCX note after normalizing LaTeX markup and citation syntax.
- All 212 `\citet`/`\citep` commands resolve to defined keys in the 178-entry bibliography. Page locators are retained.
- The original figure was extracted without modification; appendix A retains all 26 feature-definition rows.
- A full pdfLaTeX → BibTeX → pdfLaTeX sequence was checked with no undefined citations, BibTeX warnings, or layout-overflow warnings. The compiled figure and appendix table were visually inspected. The desktop editor's compiler was also checked.
- The original DOCX, its supplied PDF export, presentation, and style guide remain unchanged. Generated build files and the verification PDF are not retained in this source folder.
