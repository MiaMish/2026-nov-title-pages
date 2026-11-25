# Broad explicit Commandino references

Author-requested analysis and release promotion, 25 November 2026, for *Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education*.

Apply the author-clarified broad Clavius policy to Federico Commandino: count explicit title-page names, including his own translations/commentaries, commissioned or revised vernacularization, source-version claims and advertised accompanying works. This does not imply that all named items follow his Elements translation.

Population: 278 active Elements items, retained reprints counted separately and fixed temporary holds excluded. All 272 accepted own-item title texts were screened after removing case, spacing, punctuation and line breaks, using com(m)and/kom(m)and stems. Ten candidates were read in context; nine name Commandino and London_1680–81 instead has generic royal “Command” wording. Prior own-item semantic review records produced no additional candidate. No fresh image inspection, transcription, source witness, identity disambiguation or representative inheritance.

The existing `has_commandino_reference` category was unpopulated; it now records nine yes, 263 no and six unassessed. Its assessment scope is the 278 active Elements items; other mathematical works are outside this pass. The category is an enum with yes/no/uncertain/unassessed, preserving missing evidence separately from negative findings. Existing category count is unchanged.

| City | Items | Years |
|---|---:|---|
| Pesaro | 3 | 1572, 1619 (two distinct items) |
| London | 2 | 1620, 1661 |
| Naples | 2 | 1679, 1702 |
| Urbino | 1 | 1575 |
| Oxford | 1 | 1701 |
| Total | 9 | |

Pesaro_1619 (Latin) and Pesaro_1619a (Italian) are distinct retained publications, not duplicates. London_1661 names Commandino for the accompanying *Divisions* treatise; it does not claim the Elements text follows his version. Four source-version items are London_1620, Naples_1679, Naples_1702 and Oxford_1701. The four other references are title-attested translation/commentary or commissioning/revision credits: Pesaro_1572, Pesaro_1619, Pesaro_1619a and Urbino_1575. Do not infer that Commandino alone made the vernacular translations.

Every positive has exact wording, Unicode offsets, transcription SHA-256 and prior witness reference. All nine have an evidence-backed person relationship to the existing Federico Commandino record: four source_author, four author_presenter and one editor (the accompanying-work publication claim). Imported adapter associations remain unchanged; the exact wording preserves the limits of each role.

Authored research inputs: `research/data/commandino-reference/scheme.json` and `review.json`. These are explicitly promoted at the author's request to `dataset/scripts/inputs/commandino_reference_*_2026-11-25.json`, with the necessary exporter, validator and category provenance. Individual agent interpretations and manuscript wording await author review. No corpus membership or manuscript file changed.

`positive_items.csv` provides all nine records with exact evidence and provenance. `item_readings.csv` provides all 278 decisions. `summary.json` records counts, scope, subtypes and authored-input hashes.

Reproduce from the repository root:

```sh
python3 research/scripts/build_commandino_reference.py
python3 research/scripts/check_base_keys.py
```

The research script validates the released category/evidence/person links and requires byte-identical authored/promoted inputs before calculating totals. Manuscript follow-up: nine is the broad named-reference count; distinguish the London 1661 accompanying-work claim when discussing reliance on Commandino's Elements version.
