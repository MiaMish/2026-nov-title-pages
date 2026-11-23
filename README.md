# Euclid title pages

One Git repository, two separate projects:

| Folder | Purpose |
|---|---|
| [`research/`](research/README.md) | Research inputs, analyses, reports, source investigations and tools used to prepare the dataset. |
| [`dataset/`](dataset/README.md) | The self-contained Zenodo release package: data, evidence, documentation, provenance and reproducibility scripts. |

The manuscript lives in a separate repository. Research outputs and local source archives are outside the deposit. The dataset rebuild needs nothing from `research/`.

## Wrap-up policy

The current dataset is the release boundary. Develop analyses in `research/`. Promote accepted results and their necessary methods/provenance into `dataset/` when needed for Zenodo, including deliberately added categories or LLM semantic extraction. Do not expand transcriptions, source coverage or classifications incidentally during cleanup. Verified factual errors must be corrected, with the evidence and consequences for numbers and manuscript claims made explicit.

Every file change under `dataset/` is a release change. Check for drift with:

```sh
python3 research/scripts/check_dataset_boundary.py
python3 research/scripts/check_dataset_boundary.py --validate
```

The second command validates and rebuilds a temporary copy, leaving the release untouched. The baseline and author-facing change record live in [`research/release-control/`](research/release-control/README.md). Passing checks does not acknowledge a manuscript change on the author's behalf.
