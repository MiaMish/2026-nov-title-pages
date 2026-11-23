# Frozen metadata snapshot

These five CSV files were recovered from `MiaMish/elements-dh` commit `85e2936a67c984956770b8217aff53ae1b02e78f`, under `ocrflow/store/items_metadata/`. Each file matches the SHA-256 recorded by the original title-page study. Four live metadata files had changed by extraction on 14 November 2026; those newer versions were deliberately not substituted.

The three analysis scripts needing metadata now read these local files. No sibling checkout, symlink, server, or database is required. Keep the full snapshots: format and author/editor analyses can use rows beyond the 320-edition print-geography population.

- `items_print.csv`: edition metadata, including year, city, language, format, and diagram flags.
- `metadata_elements_print.csv`: Elements membership and author/editor metadata.
- `cluster_items.csv`: edition-to-cluster links.
- `clusters.csv`: cluster definitions, including reprint clusters.
- `title_page.csv`: title-page metadata, including source and destination languages.

Checksums with local paths are in `../base_keys/metadata_checksums.sha256`. The original path-based manifest is preserved in `../base_keys/original_metadata_checksums.sha256`. Machine-readable origin records, including the separately copied earlier classification evidence, are in `../imported_sources.json`.
