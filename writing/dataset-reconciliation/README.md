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

## Remaining research and paper work

The eligible 23-category pass and first-release model are complete. Apply the proposed numerical and definition changes to the manuscript when authorized; interpret the comparisons using their assessed denominators and source coverage.

The current release intentionally omits regional grouping and external person-authority links. Broader format completion, further image recovery and verified reprint genealogy remain optional future research. The 52 suspected relationships are candidates, not a reconstructed lineage. Remaining category-specific uncertainties are reported separately from missing-source coverage; a targeted review can be considered where a retained paper argument depends on them.

The 21 duplicate merges and other source corrections can later be reconciled with elements-dh through the preserved provenance. No upstream metadata has been changed by this release work.
