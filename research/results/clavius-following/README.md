# Explicit Clavius references and source-following claims

Author-requested scoped extension, 25 November 2026, for *Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education*.

Inputs: 278 active Elements items, including retained reprints separately and excluding fixed temporary holds. Authored scheme/readings are in `research/data/clavius-following/`; the current chat explicitly authorizes adding/populating categories and person links and deriving a traceable answer. These inputs are deliberately promoted to the release as `clavius_following_*_2026-11-25.json`. Individual agent interpretations remain subject to author review.

The author clarified that the requested count is the broad named reference, including authorship of Clavius’s own editions. Populate the existing, previously unpopulated `has_clavius_reference` category: 13 yes, 259 no, six unassessed. Its recorded assessment scope is the 278 active Elements items, not other mathematical books. The broad category is now an enum distinguishing missing evidence (unassessed) from uncertainty and negative findings.

| City | Items | Years |
|---|---:|---|
| Rome | 5 | 1574, 1589, 1603, 1629, 1655 |
| Cologne | 3 | 1591, 1607, 1627 |
| Frankfurt | 2 | 1607, 1654 |
| Graz | 1 | 1636 |
| Amsterdam | 1 | 1662 |
| Mainz | 1 | 1611–1612 |

The author confirmed `clavius1629` and `clavius-and-grienberger1629` are duplicate citation keys for the single Rome_1629 item: count it once. Mainz_1611_1612 is an additional broad reference on the selected collected-works title page, not a newly added corpus item; its imprint is dated 1612. Without Mainz, the examples supplied by the author comprise 12 distinct items.

The separate new `tp_clavius_source_following` category records six stronger source-use claims: Cologne_1607 and Cologne_1627 advertise collation/correction/augmentation against exemplars of Clavius and others; Rome_1629, Graz_1636 and Rome_1655 abridge his larger commentaries; Amsterdam_1662 translates/incorporates his appended sixteenth book only. The other seven broad references are authorship claims. The narrower category has six yes, 266 no and six unassessed. Neither category establishes a verified textual genealogy or that every adaptation translates Clavius throughout.

Method: screen all 272 accepted own-item title transcriptions with normalized Clavi/Claui/Klavi/Klaui stems (case, spacing, punctuation and line breaks removed), then read all 13 candidates in context. Check prior own-item semantic review records for additional name evidence; no further candidate was found. Positive readings preserve exact wording, Unicode offsets, transcription hashes and prior witness records. Negative findings mean no explicit named claim in the available selected text under this procedure, not absence of historical influence. Six absent/unusable title texts are unassessed. No fresh image inspection, transcription, source witness or representative inheritance was introduced.

Person links: seven evidence-backed `author_presenter` relationships for Clavius's own editions/collected work, and six `source_author` relationships for source dependence, all pointing to the existing Christopher Clavius person. Imported adapter associations are unchanged. The six source-author links and broad reference annotations each point to literal supporting evidence, even where the same passage supports both categories.

`positive_items.csv` gives all 13 items, dates, cities, exact wording, subtype, rationale, offsets, hashes and provenance. `item_readings.csv` includes all 278 records and both category values; `summary.json` records counts, denominators and authored-input hashes.

Rebuild from the repository root:

```sh
python3 research/scripts/build_clavius_following.py
python3 research/scripts/check_base_keys.py
```

Manuscript follow-up: use 13 for the broad reference count across six cities; explain Mainz's collected-works title leaf if discussing a narrower set. Use six only for the distinct advertised source-use claim, and qualify Amsterdam's appended-book-only relationship. No manuscript files were edited. Individual agent readings and manuscript wording remain for author review.
