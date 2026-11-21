# Codebook

Status: incomplete development version 0.5.0.

## Layers and keys

Historical evidence comprises bibliographic metadata in `items.csv`, source-copy records and media/transcriptions. Researcher interpretation comprises segments, annotations, entity identifications, relationships and historical regions. `bibliographic_category` is an interpretation stored with the item metadata for convenience.

`item_id` identifies the neutral research unit throughout. Each item has one title-page record. Multiple source copies are recorded in `title_page_sources.csv`; they are witnesses/access sources, not additional items. Person and place identifiers represent literal frozen metadata labels, not completed authority disambiguation.

## Missing values and evidence

Empty CSV cells are missing. Explicit yes/no/unknown decisions are distinct from a missing annotation. Retained false markers describe the retained classification, not demonstrated historical absence. `retained_unverified` does not claim a new human review. `unreviewed` marks imported person relationships awaiting disambiguation. Annotation evidence links now identify reproducible lexical triggers under the recovered historical rule, in the item's own extracted segments. They are computational evidence, not a new semantic reading. No cross-item or merely nearby segment is used as evidence.

## Recovered historical rules

The June chat 'Reassess title page trends' preserves the exact Python predicates for the 11 exported claim markers, 26 granular social markers, and the earlier broad religious marker. Their replay reproduces all 30,856 retained representative-level decisions checked. Some historical feature values were aggregated at representative/reprint-group level and differ from the own-item segments; disagreements are identified in annotation notes and scripts/inputs/recovered/replay_audit.json. Retained decisions are not silently replaced by own-item replays.

The recovered eight-way assignments reproduce the 78-item historical heuristic. It searched metadata and subject labels as well as title-page text, with later keyword matches overriding earlier ones. Its original note explicitly calls the scheme provisional. Narrow categories such as brevity, philological restoration, symbolic/algebraic method and institutional audience remain distinct; the broad recovered markers do not automatically populate them. Operational rules can be much broader than their interpretive labels: canonical identity includes generic geometry/principles terms; translation includes language names; named_private_patron means any dedication; the legacy Jesuit union can match non-Jesuit religious wording.

## Transcriptions and segments

Imported transcription files concatenate title and imprint with a blank line and final newline. New visual transcriptions and copy-specific decisions are recorded in scripts/inputs/source_evidence.json. Printed engraved title pages qualify even if a local filename says frontispiece; separate frontispieces and colophons are excluded. Long s and letter spacing are normalized only where the recorded method says so. Manuscript additions are excluded, except that the author has explicitly accepted the handwritten title of bib-174 as a substitute; its text remains unavailable pending verification. s.l_1650 has no title page; Venice_1482 has an opening heading rather than a separate title page. Both remain bibliographic records and are excluded from title-page analysis. All other unverified cases remain explicit; a missing transcription does not mean no title page existed.

All 845 items have an explicit source-comparison outcome in `title_pages.csv`, with methods, inspected image hashes, qualifications and additive corrections in `scripts/inputs/source_comparison.json`. Matched means visual title/work and available-imprint agreement, not exhaustive diplomatic proofreading or proof of the original physical copy. Corrected marks documented changes to imported text. Conflicting records and placeholder/missing texts receive no distributed transcription, segments or title-page semantic classifications; their original imports remain in the frozen input snapshot. No-local-image texts remain available as explicitly unverified imports. The systematic numbered-image filename mismatch is documented without transferring another witness’s permissions. A general title or a specified volume title is analysed as one leaf; unseen additional volume titles are not combined with it.

A segment is a literal span of the distributed transcription, carrying an imported category assignment. Joined historical extractions are split at ` | `, then aligned conservatively after normalization of case, whitespace, compatibility ligatures/long s and line-wrap hyphenation. The original source substring and exact Unicode code-point offsets are exported. Ambiguous or unmatched extractions are omitted from segments and recorded in scripts/inputs/segmentation_audit.json; original values remain in the input snapshot. No reading order is inferred from feature columns. This verifies textual location, not semantic categorization or source-copy identity. Items without title text receive no title-page semantic annotations. The 26 Appendix A categories and three additional extraction categories are defined separately from their observed assignments. Empty categories do not imply assessed absence.

## Reproduction and counting

The package is restricted to dated items within 1482–1705. Its 845 records start from 812 comparison representatives and 292 items in the period-restricted frozen geography source population. Author corrections yield 260 Elements and 552 other comparison representatives and 291 Elements-geography items. The Rotterdam Stevin item 1QQS64 is excluded from Elements geography but retained as a related-item witness for RH6KEE. Elements-only memberships follow documented item categorizations; frozen source memberships remain distinguishable in the input snapshot. The former unrestricted population and its 25 extra items are excluded. There is no complete preserved raw-to-matrix reconstruction. The bundled selected-input snapshot is the explicit reproduction boundary for this export.

Date filtering and quarter-century assignment use year_start. By author instruction, London_1680–81 is dated to 1680, Mainz_1611_1612 to 1611, and bib-248 to 1491; year_end equals year_start for these items, and their source dates are preserved in notes. Language capitalization is normalized and comma-separated languages are counted individually; multilingual items can contribute to several denominators. Firenze is normalized to Florence and Louvain to Leuven, with original labels preserved in item_places.place_as_recorded. Profiles group the complete literal author/editor string; they are not automatically individual-person counts or established textual lineages.

`reprint_of` imports the explicit related-item field from elements-dh's selected-studies metadata export. Where that field has no entry, an explicit two-member reprint cluster with both members included supplies an unambiguous related-item link; its cluster ID is recorded in notes. Larger or conflicting clusters do not generate arbitrary targets. Reciprocal and forward-date links record related items, not a demonstrated chronological genealogy. Only in-package targets are foreign-keyed; references to outside targets are preserved in item notes and the source snapshot. Representative mapping remains a separate analytical mapping. Classifications are exported only for their own representative items; no semantic flags are silently propagated to other title pages.

The reason included in 'Euclid in print' catalog is assigned from explicit origin_eip_csv membership in the imported corpus metadata. Absence of that provenance tag does not establish that an item is absent from the catalogue. Other inclusion rationales remain unassigned until documented. See the catalogue reference in README.md.

## Image rights

Rights are interpreted per source-copy row. Public-domain/no-copyright declarations and explicit CC BY 4.0 statements can qualify a matching local image for inclusion. Restrictive, qualified, unknown or absent statements are not automatically cleared. The selected permitted image is copied byte-for-byte in its original format. Other copies retain their source links and statements even when no image is distributed. Explicit new examinations and rights checks are recorded in source_evidence.json. The reproducible OCR coverage screen in source_screen.json is a triage aid, not visual verification or proof of source-copy alignment. Known wrong-work images and dedication leaves are excluded from title-page use with the reason retained on their source rows.

## Tables and columns

### items.csv

Included bibliographic items; item is a neutral research unit.

Primary key: `item_id`.

| Column | Definition |
|---|---|
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `short_title` | Identifying title from frozen bibliographic metadata; empty where absent. |
| `year_start` | First publication year, with explicitly documented author-selected single-year decisions applied. |
| `year_end` | Last publication year; equals year_start for a single year, including author-resolved slash dates. |
| `ustc_id` | USTC identifier stored as text; dash-only placeholders become missing. |
| `bibliographic_category` | Research categorization: Elements or other mathematical book. |
| `format` | Normalized bibliographical format; 2=Folio, 4=Quarto, 6=Sexto, 8=Octavo, 12=Duodecimo, 18=Octodecimo. |
| `languages` | Comma-separated normalized bibliographic language names; not title-page language-transfer claims. |
| `elements_books` | Book coverage as retained in frozen Elements metadata, without silently revising it. |
| `reprint_of` | Related included item ID from the explicit source reprint_of field, or an unambiguous two-member reprint cluster documented in notes; reciprocal and forward-date links do not imply chronological direction. Blank does not establish independence. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### title_pages.csv

One title-page record per item; selected image and transcription access.

Primary key: `item_id`.

| Column | Definition |
|---|---|
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `title_page_status` | printed or handwritten_substitute where established by source inspection/author decision; absent for an established missing title page; unverified otherwise. Unavailable text does not establish absence. |
| `source_comparison_status` | matched/corrected: visual title identity and available-imprint comparison, not a full diplomatic proofread or proof of original physical-copy provenance; conflicting: unresolved work/printing/page/text discrepancy, withheld from title-page analysis; no_local_image: imported text remains unverified; missing_transcription: no usable text; absent: established no separate title page. Details and inspected image hashes are in scripts/inputs/source_comparison.json. |
| `holding_institution` | Explicitly recorded holding institution; not inferred from a website domain. |
| `shelfmark` | Shelfmark/copy description as retained by the source metadata. |
| `source_url` | Source-copy access link as recorded; not a blanket catalogue provenance claim. |
| `facsimile_url` | Recorded facsimile access link; may equal source_url. |
| `image_path` | Package-relative path to the selected permitted image; original file format retained. |
| `transcription_path` | Package-relative UTF-8 transcription path, when title text is available. |
| `transcription_source` | Reference to the separately imported transcription snapshot. |
| `transcription_method` | Recorded transcription method; unknown when absent from the source. |
| `image_examined` | Documented researcher examination: yes/no/unknown. File existence does not establish examination. |
| `has_illustration` | yes/no/unknown on the selected title page; excludes printer's devices, small ornaments, decorative frames and bleed-through. Engraved scenes, portraits and mathematical diagrams qualify. Unknown unless specifically assessed. |
| `image_rights_statement` | Verbatim recorded rights statement for this source copy, not an assertion about every copy. |
| `image_rights_url` | Explicit rights URL, or a canonical licence URL identified by an explicit licence label. |
| `image_redistribution_status` | permitted/not_permitted/unclear for this package; restrictive or ambiguous statements are not automatically cleared. |
| `rights_basis` | Basis for interpreting recorded image rights; source metadata rather than a fresh institutional permission. |
| `rights_checked_date` | Date recorded rights metadata was interpreted; not the date a source website was independently audited. |
| `transcription_rights_statement` | Recorded transcription rights; unknown where none were supplied. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### title_page_sources.csv

All retained source-copy references and their individual image rights.

Primary key: `source_id`.

| Column | Definition |
|---|---|
| `source_id` | Deterministic identifier for a source-copy row, without introducing a second title-page identity. |
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `source_url` | Source-copy access link as recorded; not a blanket catalogue provenance claim. |
| `facsimile_url` | Recorded facsimile access link; may equal source_url. |
| `shelfmark` | Shelfmark/copy description as retained by the source metadata. |
| `volume` | Volume label retained from source-copy metadata. |
| `source_image_filename` | Original filename identifying the exact source-copy image; not itself a package path. |
| `image_rights_statement` | Verbatim recorded rights statement for this source copy, not an assertion about every copy. |
| `image_rights_url` | Explicit rights URL, or a canonical licence URL identified by an explicit licence label. |
| `image_redistribution_status` | permitted/not_permitted/unclear for this package; restrictive or ambiguous statements are not automatically cleared. |
| `rights_basis` | Basis for interpreting recorded image rights; source metadata rather than a fresh institutional permission. |
| `rights_checked_date` | Date recorded rights metadata was interpreted; not the date a source website was independently audited. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### segments.csv

Selected extracted textual features, not a reconstructed reading sequence.

Primary key: `segment_id`.

| Column | Definition |
|---|---|
| `segment_id` | Deterministic identifier for an item/category/transcription span; can change when the source text changes. |
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `segment_order` | Established reading order, if available; not inferred from feature-column order. |
| `category_id` | Identifier defined in classification_scheme.csv. |
| `text` | Literal substring of the distributed transcription. Historical joined phrases are split and only uniquely aligned spans are exported; semantic category remains unverified unless separately reviewed. |
| `start_offset` | Zero-based inclusive Unicode code-point offset in the distributed transcription; always supplied for exported spans. |
| `end_offset` | Zero-based exclusive offset in that transcription; Python Unicode code-point indexing. |
| `review_status` | retained_unverified or unreviewed, until a documented human review supports reviewed. |
| `source_reference` | Package-relative source snapshot reference, with a JSON Pointer after # where applicable. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### annotations.csv

Item-level interpretations and explicit analysis memberships.

Primary key: `annotation_id`.

| Column | Definition |
|---|---|
| `annotation_id` | Deterministic identifier for an item/category decision. |
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `category_id` | Identifier defined in classification_scheme.csv. |
| `value` | Category-specific value; explicit no differs from missing annotation or unknown. |
| `method` | How a decision was obtained: retained_matrix, derived_union, frozen_membership, author_curation, corpus_metadata, or recovered_heuristic. |
| `source_reference` | Package-relative source snapshot reference, with a JSON Pointer after # where applicable. |
| `review_status` | retained_unverified or unreviewed, until a documented human review supports reviewed. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### annotation_evidence.csv

Annotation-to-segment links identifying reproducible recovered-rule lexical triggers; not newly reviewed semantic interpretations.

Primary key: `annotation_id`, `segment_id`.

| Column | Definition |
|---|---|
| `annotation_id` | Deterministic identifier for an item/category decision. |
| `segment_id` | Deterministic identifier for an item/category/transcription span; can change when the source text changes. |

### classification_scheme.csv

Segmentation, semantic, historical and analysis-membership definitions.

Primary key: `category_id`.

| Column | Definition |
|---|---|
| `category_id` | Identifier defined in classification_scheme.csv. |
| `category_group` | segmentation, social_institutional, intellectual_positioning, mediating_acts, named_references, historical_categorization, or analysis_membership. |
| `label` | Human-readable category name. |
| `definition` | Meaning and scope of the category or region. |
| `applies_to` | segment for segmentation categories; item for annotations. |
| `value_type` | text, boolean, or enum; booleans use yes/no/unknown. |
| `allowed_values` | JSON array of permitted values, or [] for unrestricted text. |
| `decision_rule` | Operational rule or explicit retained-input boundary; no claim to a missing historical tagging algorithm. |

### persons.csv

Literal bibliographic name identities; authority disambiguation is incomplete.

Primary key: `person_id`.

| Column | Definition |
|---|---|
| `person_id` | Stable identifier derived from a literal normalized bibliographic name. |
| `preferred_name` | Retained bibliographic person name or normalized printing-place name; author-approved Florence and Leuven aliases are applied. |
| `identification_note` | Identification basis and limits, where necessary. |

### person_links.csv

External person authority and reference links.

Primary key: `person_id`, `link_type`, `url`.

| Column | Definition |
|---|---|
| `person_id` | Stable identifier derived from a literal normalized bibliographic name. |
| `link_type` | Named authority or reference service, such as VIAF or Wikipedia. |
| `url` | External authority/reference URL. |

### item_persons.csv

Bibliographic person relationships and literal adapter-profile groupings.

Primary key: `item_id`, `person_id`, `relationship_type`.

| Column | Definition |
|---|---|
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `person_id` | Stable identifier derived from a literal normalized bibliographic name. |
| `relationship_type` | adapter for imported author/editor associations; printing_place for imported places. |
| `name_as_recorded` | Name token retained from the bibliographic author/editor field. |
| `role_as_recorded` | Explicit historical role wording, only when supported; not inferred from a metadata association. |
| `adapter_profile_id` | Literal joint author/editor grouping identifier; not an established textual genealogy. |
| `adapter_profile_label` | Complete frozen author/editor string defining the literal grouping. |
| `evidence_segment_id` | Explicit supporting segment, when established; no heuristic evidence attribution. |
| `source_reference` | Package-relative source snapshot reference, with a JSON Pointer after # where applicable. |
| `review_status` | retained_unverified or unreviewed, until a documented human review supports reviewed. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### places.csv

Distinct printing-place labels from frozen metadata.

Primary key: `place_id`.

| Column | Definition |
|---|---|
| `place_id` | Stable identifier for a distinct retained printing-place label. |
| `preferred_name` | Retained bibliographic person name or normalized printing-place name; author-approved Florence and Leuven aliases are applied. |
| `identification_note` | Identification basis and limits, where necessary. |

### item_places.csv

Printing places attributed to items in frozen metadata.

Primary key: `item_id`, `place_id`, `relationship_type`.

| Column | Definition |
|---|---|
| `item_id` | Stable item key, preserved verbatim from the research inputs. |
| `place_id` | Stable identifier for a distinct retained printing-place label. |
| `relationship_type` | adapter for imported author/editor associations; printing_place for imported places. |
| `place_as_recorded` | Printing-place token retained from frozen item metadata. |
| `source_reference` | Package-relative source snapshot reference, with a JSON Pointer after # where applicable. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

### regions.csv

Defined geographical analysis regions and grouping schemes.

Primary key: `region_id`.

| Column | Definition |
|---|---|
| `region_id` | Region identifier defined in regions.csv. |
| `region_name` | Human-readable region name. |
| `region_scheme` | Named geographical grouping framework; analyses must select one scheme. |
| `definition` | Meaning and scope of the category or region. |
| `source_reference` | Package-relative source snapshot reference, with a JSON Pointer after # where applicable. |

### place_regions.csv

Many-to-many place-to-region assignments.

Primary key: `place_id`, `region_id`.

| Column | Definition |
|---|---|
| `place_id` | Stable identifier for a distinct retained printing-place label. |
| `region_id` | Region identifier defined in regions.csv. |
| `notes` | Source qualifications or factual processing notes; no editorial task placeholders. |

