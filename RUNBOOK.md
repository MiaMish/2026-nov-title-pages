# Title-Page Analysis Runbook

## Normal Return Path

1. Read `README.md`.
2. Read `results/report/report.md` for the argument.
3. Use `DATA_GUIDE.md` to choose evidence at the correct row grain.
4. Read `results/report/appendices.md` before modifying classifications or denominators.
5. Run `python3 scripts/check_base_keys.py` to verify the frozen research population and local metadata snapshot.

## Rebuild The Retained Results

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python scripts/check_base_keys.py
.venv/bin/python scripts/rebuild_report.py
```

`rebuild_report.py` runs the report analyses in dependency order and removes diagnostic outputs that are not cited by the curated report. It does not rebuild the five analysis-ready matrices from raw extraction rows; see `DATA_GUIDE.md` for that explicit provenance boundary.

## Before Changing A Conclusion

- Record the denominator and corpus scope.
- Link the conclusion to a retained table or add a clearly named final table.
- Keep representative-edition and title-page levels distinct.
- Close-read cited cases against title-page transcription/image evidence.
- Re-run the report-link validator in `rebuild_report.py`.
- Do not retain scratch tables, failed variants, review queues, or chronological phase notes.

## Optional outputs

Run `.venv/bin/python scripts/report/build_print_packet.py` for a combined Markdown/HTML reading packet. Compile `writing/october-2025-latex/main.tex` with pdfLaTeX and BibTeX, or open that project folder in a LaTeX editor. Neither operation requires the original application or repository.

Metadata refreshes must be deliberate corpus revisions: record provenance, review the fixed memberships, regenerate the affected results, and update the local checksum manifest. Do not replace the snapshot with a live source directory implicitly.
