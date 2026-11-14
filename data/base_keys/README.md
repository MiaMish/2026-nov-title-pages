# Title-Page Base Keys

These sorted, one-key-per-line files freeze the title-page populations used by the current report:

- `title_page_keys.txt`: 909 title pages, including reprints;
- `title_page_representative_keys.txt`: 843 reprint-deduplicated representatives;
- `title_page_elements_representative_keys.txt`: 286 metadata-defined Elements representatives;
- `title_page_elements_print_geography_keys.txt`: 320 Elements editions used for print-geography denominators.

New metadata keys do not enter the current study automatically. Revise these files only when deliberately creating a new corpus revision and regenerating affected results. `metadata_checksums.sha256` verifies the local frozen CSVs in `data/metadata/`. `original_metadata_checksums.sha256` preserves the source manifest with its historical `ocrflow/` paths for provenance.

Check the title-page key sets and local metadata snapshot with:

```sh
python3 scripts/check_base_keys.py
```
