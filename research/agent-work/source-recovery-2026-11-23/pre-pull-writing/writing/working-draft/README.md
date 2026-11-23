# LWW working manuscript

This is the style-alignment working copy prepared on 19 November 2026 for **Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education**. Start subsequent manuscript revisions in `main.tex` here. The historical October conversion remains unchanged in `../october-2025-latex/`.

The authority for this pass is the retained `../sources/submission-guidelines/LWW style guide ADMP (1).docx`, especially “Footnotes”, “Bibliography”, “Bibliographical references”, “Subheadings”, and “Technical details”. This is a chapter-level working adaptation of the October text, not a revision incorporating the June presentation or current report. On 22 November, the author requested application of the supported dataset reconciliation to this active draft. Current counts, reviewed comparisons, source coverage and selected source corrections are now applied; unresolved research choices are marked as explanatory `RECONCILIATION` todos, including commented plans. Individual-adapter and regional figures remain explicitly provisional. The corpus chart is regenerated from the current dataset; the historical October files remain unchanged. Bibliographic amendments and remaining discrepancies are documented in `bibliography-gaps.md`.

## Citation system

Use **full reference on first citation, short reference thereafter, in footnotes**. The guide expressly excludes author–date citations. Short references comprise surname and shortened title, plus a page locator when needed; the guide does not prescribe ibid. The bibliography uses surname first.

`biblatex` with the `verbose` style tracks first and repeated citations. `lww-style.tex` adapts the book, journal article and edited-volume chapter formats to the supplied examples: full given names as supplied, quoted article/chapter titles, italic book/journal titles, parenthesised publication details, volume and year without journal issue number, and page prefixes. `shorttitle` fields are editorial abbreviations of the supplied titles and can be refined without changing the full titles.

Inside an existing explanatory note, use:

```tex
\footnote{For discussion, see \cite[23--25]{corry2022}.}
```

For a new citation-only note at the end of a sentence, use:

```tex
... the Euclidean tradition.\footcite[23--25]{corry2022}
```

Do not put `\footcite` inside `\footnote`, since that would nest notes. Use `\citeauthor` if a scholar must be named in the prose and put the bibliographic reference in the sentence-ending note. Historical adapter names and edition dates remain legitimate prose descriptions of the primary sources.

## Applied baseline

- Communicated contribution title; chapter-level manuscript without its own table of contents.
- 11-point body, 1.5 line spacing, ragged right, paragraph indentation without blank paragraph spacing, page number only at top right.
- Same Latin Modern typeface for body and 10-point footnotes. Calibri is preferred by the guide, not mandatory. Bibliography is 12 point.
- Bibliography reading layout (20 November 2026): 1.27 cm hanging indents, 15-point line leading at 12-point type without the body's 1.5 spacing, and a 6-point gap between entries. These are author-requested PDF presentation choices, not LWW submission-template requirements: the supplied guide asks authors not to add hanging paragraphs to its Word template. Reference punctuation, source details and USTC identifiers retain the existing LWW adaptation. Online comparisons: [a published LWW bibliography](https://brill.com/display/book/9789004349261/BP000002.pdf) and [Brill conference guidance](https://www.rug.nl/research/east-asian-studies/ceasg_conference/brill-conference-publication?lang=en). Brill layouts vary by volume; the supplied guide governs the reference format.
- One level of unnumbered prose subheadings; numbered section references replaced with descriptive wording. Appendices retain explicit A–C labels because the prose refers to them.
- Single quotation marks for inline quotations; common American spellings changed in unquoted prose only. This is not a complete language edit.
- All original citation keys retained, including page locators. The 71 original explanatory notes remain; five notes were added when body citations moved to sentence endings. The figure source is cited in an existing note.
- Editorial `\todo` notes appear inline and are collected in a priority-ordered list at the end of the draft; see below.
- Supplied bibliography values retained; accents are encoded in LaTeX for the legacy BibTeX backend. Subsequent author corrections and verified bibliographic amendments are recorded in `bibliography-gaps.md` and entry-level source comments.

## Still required before submission

1. **Review remaining bibliography gaps.** The Zotero pass and 20 November frozen-metadata pass retain all 178 keys. The metadata pass matched 83 historical keys and enriched 56 formerly titleless entries (55 now have identifying titles). The author-correction/online follow-up updated 31 further records and leaves 11 explicitly incomplete entries. Corrected years retain the existing citation keys; duplicate aliases are documented. See `bibliography-gaps.md` for verification sources, remaining ambiguities and missing printers. Identifying metadata titles are not full diplomatic transcriptions. The historical October bibliography remains unchanged.
2. **Resolve the remaining USTC matches.** The 21 November live-catalogue pass examined all 98 cited keys dated before 1700: 93 now have verified or author-selected IDs in `eprint` with `eprinttype = {ustc}`, including 80 newly added IDs. Five keys remain unresolved by author instruction. The same IDs are recorded against 88 distinct companion-dataset items. `lww-style.tex` prints these in the bibliography and full first citations. The item/citation crosswalk, catalogue evidence, search log and pending candidates are in `../../dataset/scripts/inputs/ustc_verification.json`. This pass follows the author’s strict before-1700 cutoff; 1700 publications remain outside it. The guide’s broader before-1701 coverage still needs a subsequent pass.
3. **Review note prose after conversion.** Some notes originally treated author–date citations as grammatical subjects; those passages need editorial smoothing around full references. Review full/short title choices and precise page locators together with the bibliography.
4. **Review quotations and language.** Long quotations (the guide says over two lines) need indented blocks without quotation marks. Check quotation punctuation, dashes outside date ranges, number words below one hundred, all British spellings, and the author's existing translation tasks. Quotations and bibliographic titles must preserve source spelling.
5. **Prepare final figures separately.** The figure is embedded for working review. For final submission, replace it with a placement marker and retain the caption. The caption needs an image credit. Deliver final images as separately numbered JPG/TIFF files, with at least 300 dpi for greyscale/photographs or 600 dpi for line art at actual reproduction size. The retained PNG has not been relabelled as a publication-ready file.
6. **Confirm volume-level requirements with the editors.** Chapter number and author name, figure numbering such as 4.1, bibliography placement, and the actual Word template belong to the volume workflow. No chapter number or author name has been guessed. The inherited 28 mm margins are provisional because no Word template was supplied. This LaTeX working copy does not establish that final LaTeX delivery has been accepted by the editors.

## Editorial todos

`todos.tex` adapts the todo system from the Clavius project. Notes are numbered in source order, shown inline in colour, and repeated in the **List of todos** after the appendices. The list groups priorities in this order: `MUST`, `HIGH`, `MED`, `LOW`, `FN`, `CLEANUPS`, `UNCATEGORIZED`; source order is preserved within each group.

```tex
\todo{Check this claim}                 % Uncategorized (existing notes)
\todo[HIGH]{Verify the title-page quote}
\todo[FN]{Check this footnote}
\todo[CLEANUPS]{Polish this sentence}
```

Numeric aliases are `0=MUST`, `1=HIGH`, `2=MED`, `3=LOW`. Notes can contain paragraph breaks and can be used inside footnotes. Footnote review comments use the purple `FN` category; other existing notes remain uncategorized. Note text is retained. Remove a completed `\todo` from the source to remove it from both places; numbering updates on compilation. These editorial annotations and the final `\listoftodos` call should be removed for submission.

## Compile

Requires pdfLaTeX, BibTeX, `biblatex`, `logreq`, and the other packages loaded by `main.tex`. The legacy BibTeX backend is deliberate for compatibility with the existing BibTeX workflow. It warns about reduced backend functionality; the database uses ASCII LaTeX accent encodings. Biber can be adopted later if the editor supports it.

From this directory:

```sh
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The local BasicTeX installation lacked `biblatex` and `logreq`. Validation used temporary copies of these packages, including biblatex 3.21 matching TeX Live 2025; no global TeX installation was changed. Install the missing packages in the TeX environment used by your editor to compile this project there.

The generated `preview.pdf` is a reading copy, not a final submission file. Citation-key coverage, footnote count, successful compilation and representative page layouts were checked. Benign underfull-box warnings remain with the ragged-right layout; the legacy-backend and optional-csquotes notices are expected.

## Dataset reconciliation applied, 22 November 2026

See `../dataset-reconciliation/README.md` for calculations and the preserved pre-edit claim inventory. The author requested an uncommitted review copy: no commit or push was made for this pass. Eight identifying primary-source bibliography entries were added from selected dataset texts. Further person/region research, composite-category definitions and the optional eight-way reference typology remain decisions for the author, not completed analyses.
