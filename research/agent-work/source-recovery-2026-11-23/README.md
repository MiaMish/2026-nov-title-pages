# Recovery after the 23 November 2026 pull

Overleaf commit `7e78709` deleted 235 distributed transcription files and
`writing/dataset-reconciliation/render_corpus_figure.py`. All 236 were restored
byte-for-byte from pre-pull commit `fcc727f`. `restored-files.json` records their
paths, SHA-256 hashes and full source/deletion commit IDs. No existing working
files, manuscript edits, Git history or remote branches were overwritten.
The author's pre-existing untracked manuscript application log was left alone.

## Current source coverage

The inventory covers the **822-item current release**, distinct from the frozen
historical report's 909 title pages. All 808 referenced transcriptions and all
25 distributed images are present. All 778 semantically reviewed transcription
hashes match their recorded readings.

The 758 archived images with recorded hashes were found in the original
`elements-dh` image store, existing local agent attachments, distributed images,
and temporary review folders. Exact checksum-matched copies are preserved in
`images/` here (about 1.2 GiB), including all 754 image-reviewed items plus four
previously excluded images, labelled `archived_excluded_image` in the inventory.
Those four do not fill title-page gaps. No recorded witness hash remains missing. This checks
file identity against retained research records; it is not a new visual review.

**These image copies are Git-ignored and local-only. A commit or push will not
back them up.** They are outside the deposit; copying them here does not change
their redistribution status. Original source files were not moved or deleted.

The pre-existing gaps remain explicit:

- 14 items have no released transcription: five are recorded as absent title
  pages and nine lack an accepted transcription. The IDs are in `summary.json`.
- 24 author-verified text-only reviews have no selected image witness.
- 40 further items have no selected image hash; these include absent and
  unresolved/unverified title pages. They are not newly lost images.

`inventory.csv` lists every item, source status, transcription path/hash, reviewed
text verification, preserved image path/hash, source URL and existing source notes.
This recovery does not fabricate missing text or treat unverified sources as
verified evidence. Release memberships, annotations and rights remain unchanged.

## Writing versions

The Overleaf changes also modified eight writing files. Their pre-pull versions
are retained under `pre-pull-writing/`, with `pre-pull-writing.patch` showing the
changes from current HEAD back to those versions. This preserves earlier wording,
bibliography entries, figure and calculation files for comparison without
replacing the active manuscript. The PNG snapshot is also Git-ignored.

## Verification

All of these checks passed after restoration:

```sh
python3 scripts/check_base_keys.py
python3 dataset/scripts/validate_dataset.py
python3 dataset/scripts/check_standalone.py
python3 agent-work/source-recovery-2026-11-23/audit_sources.py
```

The standalone dataset rebuild was byte-identical across 914 compared files.
The final audit can be repeated using only the retained local image copies and
the dataset. The restored files and their manifest were committed and pushed as
`bf1809e`. Other recovery records and local images were excluded from that commit.

## Downloaded-image work completed offline

Further searching stopped at the author's request. All 19 already downloaded
image files are catalogued in `download-inventory.csv`, with byte counts, SHA-256
hashes and dispositions. No further online lookup was performed during this
wrap-up. `download-review.json` records source URLs and inspection notes.

- Six identified title leaves: `77RUJE`, `V3JZK3`, `Paris_1534a`, `Paris_1682`,
  `XHZ2XV`, and `bib-232`.
- Two title candidates dated by downloaded catalogue metadata, without a printed
  date on the selected leaf: `N000JX` and `bib-14`.
- The `MorisS-21-4` download is a different Mersenne work and is rejected.
  Ten other opening/section leaves remain nonselected.
- New readings for `77RUJE` and `V3JZK3` are saved in `transcriptions/`.
  The Schön reading brackets an uncertain Gothic word. Neither is independently
  proofread or a completed 23-category review.

Image paths in `download-review.json` point to originals in `new-images/`.
This source supplement leaves the frozen release and analysis denominators
unchanged. Inspection notes flag language discrepancies for Marolois and Pacioli,
Pacioli's incomplete transcription, an English translation in the Psellus imprint
field, and the incorrect shared access link for the separate `Paris_1534` record.
No research data were silently changed to resolve these qualifications.

Newly downloaded images remain local-only and Git-ignored; no new redistribution
permission is assumed. The offline catalogue and readings are uncommitted.
Regenerate them from the retained files with:

```sh
python3 agent-work/source-recovery-2026-11-23/finalize_downloads.py
```
