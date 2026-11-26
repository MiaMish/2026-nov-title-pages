# Printing geography by recorded adapter

Author-requested separate analysis, 26 November 2026, for *Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education*. This complements the joint-profile table; it does not replace it.

## Unit, population and overlap

Use all 278 active Elements items, retained reprints separately and fixed temporary holds excluded. Pool existing `relationship_type=adapter` associations by `person_id` across every joint profile. An item attributed to Clavius and Grienberger contributes once to each person’s record. Source-author, editor and author-presenter links are outside this adapter analysis: a mere Clavius/Commandino title-page reference is not automatically counted as an adapter attribution.

There are 125 existing recorded name identities, including existing uncertain labels and without new alias/authority disambiguation, plus the author-requested single unidentified Basel Boethius 1546/1570 grouping. Total: **126 adapter entities**, not 126 independently identified named historical people.

There are **315 distinct adapter–item associations** over **278 distinct bibliographic items**. Each adapter belongs to exactly one geography row. Association counts partition those 315 links. Distinct items are deduplicated within a row, but can appear in multiple rows if their associated adapters belong to different rows. The row-unique counts sum to 289, and 11 items occur in more than one row; the corpus total remains 278. No duplicate edition or extra corpus membership is created.

## Geography rules

Use the exact existing eight-region analytical map and full-extent rules from `adapter_geography_scheme_2026-11-26.json`: one known city; several cities in one region; exactly two regions; three or more regions; unassessed full extent if any associated item lacks a place. The map’s SHA-256 is locked in this analysis’s review input. No city, region or person identity is newly classified here.

Clavius has 11 associated items and Grienberger four; all four Grienberger items overlap Clavius’s set. Both have unassessed full extent because they include unknown-place s.l_1650. Their 15 links correspond to 11 distinct items. Known Rome/Graz and other printing places remain known; nothing assigns s.l_1650 to Rome or Graz.

Pooling changes Tacquet to three regions because his joint Whiston item at Cambridge contributes England. Dechales pools the Varcin and Williams joint attributions and has 16 items. Forcadel’s represented range begins in 1560 under his joint attribution, rather than 1564 for his single-name profile alone. Date ranges always mean earliest/latest active corpus items associated with the existing person ID.

| Printed in | Adapter entities | Adapter–item associations | Distinct items (overlapping rows) |
|---|---:|---:|---:|
| Single city | 91 (72.2%) | 144 | 135 |
| Several cities in one region | 16 (12.7%) | 62 | 59 |
| Exactly two regions | 15 (11.9%) | 70 | 60 |
| Three or more regions | 2 (1.6%) | 24 | 24 |
| Full extent unassessed | 2 (1.6%) | 15 | 11 |
| Overall | 126 (100%) | 315 | 278 |

## Dataset traceability

The author requested this person-based version in the same chat that required dataset traceability. Developments in `research/data/adapter-person-geography/` are deliberately promoted as a separate scoped extension: `adapter_person_print_extents` in `annotations.csv` records a canonical JSON mapping from adapter person IDs to their pooled full-extent categories for each item. Thus a shared item can explicitly map Clavius and Grienberger separately. Mapping coverage is 278/278; this counts available mappings, not complete geographical knowledge of all associated people. Unassessed individual extents remain encoded inside the mapping.

Bundled `adapter_person_geography_scheme_2026-11-26.json`, `adapter_person_geography_review_2026-11-26.json` and `adapter_person_geography.py` preserve the task, counting rules, each person’s exact item/profile/city/region sets and every item’s adapter-category mapping. This adds no textual evidence, source witness, person record, authority identity, adapter relationship, place assignment or membership. Existing joint-profile annotations and title-page readings are unchanged.

Outputs:

- `adapter_assignments.csv`: 126 person/group IDs, labels, identity type, items, known places/regions, missing-place IDs and date endpoints.
- `adapter_item_associations.csv`: all 315 deduplicated person–item pairs with extent and provenance.
- `item_assignments.csv`: all 278 item-to-person/extent mappings.
- `table.csv`, `table.md`, `table.tex`: dated examples and explicit association/distinct-item counts; LaTeX requires booktabs and tabularx.
- `summary.json`: denominators, counts, cross-row item IDs and input hashes.

Reproduce from the repository root:

```sh
python3 research/scripts/build_adapter_person_geography.py
python3 research/scripts/check_base_keys.py
```

The script requires byte-identical research/promoted inputs and validates every released mapping against existing metadata before calculating results. The dataset standalone rebuild needs no research files. Manuscript follow-up: clearly distinguish recorded adapters, joint profiles, adapter–item links and distinct items. Do not present 315 as the edition count or sum the row-unique counts as a corpus total. No manuscript file was edited. No new disambiguation or human double review is claimed.
