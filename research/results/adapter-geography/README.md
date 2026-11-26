# Current adapter-profile printing geography

Author-requested table for *Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education*, 26 November 2026. Explicit row rules and preservation of joint profiles replace the old provisional table. Subsequent author adapter assignments are included below.

## Population, profiles and author assignments

Use the 278 active Elements items, including retained reprints separately and excluding fixed temporary holds. Group only `relationship_type=adapter` by complete metadata `adapter_profile_id`, including explicit author-assigned uncertain/unidentified profiles. Source-author, editor and author-presenter links do not change these groupings. Joint profiles remain joint; this is not a count of disambiguated individual people, textual traditions or all editions ever published by someone.

All 278 active items now have one of 120 profiles, following these explicit author decisions:

- Strasbourg_1538 and Strasbourg_1559 both use **Josias Rihel (?)**. The author identifies 1559 as a reimpression of 1538; uncertainty in the name is retained.
- Basel_1546a and Basel_1570 use one **Unidentified adapter (Basel Boethius 1546/1570)** profile. This is an author-defined anonymous counting group, not an identified person or a name printed on the leaf, and is not linked to any other item.
- s.l_1650 uses only Rome_1629’s joint **Christopher Clavius, Christoph Grienberger** adapters, as explicitly selected by the author. Grienberger abridges Clavius; Durandus’s separate trigonometry contribution at Graz is not imported. **No printing place or other metadata is copied.** s.l_1650’s place remains unknown, date c.1650, and its absent title-page evidence and semantic readings remain unchanged. Its library’s presumed textual relationship is not upgraded to a verified textual genealogy or a place attribution.

Frozen curation/snapshots are unchanged; a separate bounded author-decision overlay drives the release. Full instructions, attribution limits and protected original s.l_1650 fields/title record are in `dataset/scripts/inputs/adapter_profile_decisions_2026-11-26.json`. Prior profile assignments are preserved in the review input.

## Rules and regional model

The author approved mutually exclusive categories based on the union of known normalized printing-place IDs across all active items of each complete profile:

1. Single city: exactly one place, with no associated item missing its place.
2. Several cities in one region: two or more places, all in one fixed study region, with no missing place.
3. Exactly two regions: known places span two regions, with no missing place. No directed route is inferred.
4. Three or more regions: known places span at least three regions, with no missing place.
5. Geographical extent unassessed: any missing place within the profile (or missing profile, if one were to occur).

Consequently, the joint Clavius/Grienberger profile has unassessed **full geographical extent**: Rome_1629 and Rome_1655 retain known Rome printing places; s.l_1650 has an unknown place. The profile’s three items inherit unassessed full extent; this does **not** say that the two Rome items have unknown places or that s.l_1650 was printed in Rome. All other 275 items have assessed profile geography.

Repeated individual-person links within a joint profile are deduplicated. Multiple distinct profiles on one item cause validation failure instead of overlapping counts. Profile percentages use all 120; item percentages use all 278.

All 56 active normalized places are mapped explicitly to eight broad analytical study groups: France, Italy, Low Countries, German lands, England, Swiss lands, Iberia and Scandinavia. These are neither modern country borders nor dated sovereignties. Fixed conventions include Douai in Low Countries; Strasbourg/Vienna/Graz in German lands; Basel/Geneva/Lausanne in Swiss lands. The authored map and rationale are exported as `place_regions.csv`; assignments remain reviewable. The separate French-language table’s present-day-France definition is not applied here.

## Current results

| Printed in | Adapter profiles | Items |
|---|---:|---:|
| Single city | 89 (74.2%) | 141 (50.7%) |
| Several cities in one region | 15 (12.5%) | 56 (20.1%) |
| Exactly two regions | 14 (11.7%) | 65 (23.4%) |
| Three or more regions | 1 (0.8%) | 13 (4.7%) |
| Geographical extent unassessed | 1 (0.8%) | 3 (1.1%) |
| Total | 120 (100%) | 278 (100%) |

Clavius’s own literal profile and Tacquet’s profile are in exactly two regions. Dechales is the only three-plus profile. The separate joint Clavius/Grienberger profile is incomplete as described above. Earlier figures of 119 profiles / 274 profiled items and four missing profiles describe the situation before these author decisions, not current results. The earlier chat count of 90 single-city individual name labels is a different counting unit.

Example dates are the earliest `year_start` to latest `year_end` among active items of that exact profile. They describe corpus representation, not a lifetime, continuous yearly publication or complete historical bibliography.

## Traceability and reproduction

Authored inputs are in `research/data/adapter-geography/`; necessary scheme, inventory, author instructions and computation are deliberately promoted to `dataset/scripts/inputs/adapter_geography_*_2026-11-26.json`, `adapter_profile_decisions_2026-11-26.json` and `dataset/scripts/adapter_geography.py`. The original request explicitly authorized recording needed classifications; the author approved row rules and joint-profile unit and later provided the bounded adapter assignments. Individual regional mappings and manuscript wording remain reviewable.

Every active Elements item has an `adapter_profile_print_extent` annotation with a provenance reference to its profile-derived assignment. This is bibliographic metadata, independent of title-page availability. No textual evidence span is invented, no source witness added, and no title-page semantic annotation inherited.

Outputs:

- `table.csv`, `table.md`, `table.tex`: current replacement table, with dated examples; LaTeX requires booktabs.
- `profile_assignments.csv`: all 120 profile labels/IDs, exact items, year endpoints, city/region sets and classes.
- `item_assignments.csv`: all 278 item/profile assignments, full-extent classes, rationale and source reference.
- `place_regions.csv`: 56 fixed place-region mappings and rationale.
- `summary.json`: denominators, count partitions, incomplete-geography item IDs and SHA-256 hashes.

```sh
python3 research/scripts/build_adapter_geography.py
python3 research/scripts/check_base_keys.py
```

The research script requires identical authored/promoted inputs and validates released annotations, author adapter assignments and every profile calculation before exporting the table. Dataset rebuilding has no research dependency. Validators preserve s.l_1650’s non-note bibliographic fields and selected-title record and reject any printing-place association for it.

Manuscript follow-up: use the updated 120-profile/278-item table and exact region-count labels; distinguish incomplete profile extent from missing adapter or unknown place of every item. No manuscript files were edited. Original historical research populations and the original release baseline remain preserved.
