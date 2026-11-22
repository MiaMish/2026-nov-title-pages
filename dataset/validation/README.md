# Dataset validation records

These are current checks of the dataset, intended for the author and data reusers. They are not agent scratch files or manuscript analysis.

- `standalone_rebuild.json`: schema, key, value, evidence, rights, frozen-membership and isolated rebuild checks.
- `semantic_coverage.json`: verified-source and 23-category coverage, including explicit missing-source scope.
- `metadata_audit.json`: known missing metadata and relationship flags; an inventory, not a mandate for further enrichment.

From the dataset directory, run `python3 scripts/build_dataset.py` and `python3 scripts/check_standalone.py`. The latter refreshes these reports and `SHA256SUMS`. It creates only a temporary isolated copy, which is removed automatically; it creates no ZIP or releases directory.
