# Manuscript numbers and dataset reconciliation

These are paper-preparation deliverables for Mia, separate from the Zenodo dataset. The active manuscript remains `writing/working-draft/main.tex`; it has not been edited by the calculation scripts.

- `claims.csv`: 321 calculation rows recording manuscript locations, existing claims, populations, units, supported values, definitions and proposed revisions. Several rows can address one claim.
- `calculation_evidence.json`: contributing item IDs, source coverage, matched strata, dataset hashes and manuscript source hash.
- `paper_numbers.json`: descriptive counts and comparisons, with reviewed classifications and historical lexical measures kept distinct.
- `inputs/`: manuscript-specific inventory and crosswalk inputs.

Recalculate from the repository root:

```sh
python3 writing/dataset-reconciliation/reconcile_numbers.py
python3 writing/dataset-reconciliation/reproduce_paper_numbers.py > writing/dataset-reconciliation/paper_numbers.json
```

Both scripts read the single current `dataset/` folder. The reconciliation uses its saved manuscript inventory by default and never edits manuscript files. These files are for revising the paper and are not included in the dataset deposit.
