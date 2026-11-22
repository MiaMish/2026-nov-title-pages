#!/usr/bin/env python3
"""Calculate paper-facing numbers directly from the released CSV resources.

Prints JSON to stdout; it does not revise the manuscript or create extra tables.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / 'dataset'
MEDIATION = ["claim_method_demonstration_order", "claim_translation_vernacularization_transfer",
             "claim_correction_revision_accuracy", "claim_augmentation_enrichment_composition",
             "claim_selection_extraction_abridgment"]


def read(name):
    with (ROOT / "data" / (name + ".csv")).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    items = {r["item_id"]: r for r in read("items")}
    annotations = {(r["item_id"], r["category_id"]): r["value"] for r in read("annotations")}
    places = read("item_places")

    def yes(key, category):
        return annotations.get((key, category)) == "yes"

    def rate(keys, category):
        observed = [key for key in keys if annotations.get((key, category)) in {"yes", "no"}]
        count = sum(yes(key, category) for key in observed)
        return {"count": count, "denominator": len(observed), "unknown_or_unassessed": len(keys) - len(observed),
                "uncertain": sum(annotations.get((key, category)) == "uncertain" for key in keys),
                "unassessed_or_missing": sum(annotations.get((key, category), "unassessed") in {"unassessed", "unknown"} for key in keys),
                "percent": round(100 * count / len(observed), 1) if observed else None}

    package = json.loads((ROOT / 'datapackage.json').read_text())
    result = {"status": package['x-status'], "version":package['version'], "counting_rule": "Explicit analysis memberships; year_start for period allocation; each normalized metadata language counted individually."}
    result['primary_paper_evidence'] = 'reviewed_comparison and reviewed_jesuit_comparison; author-approved source readings with category-specific denominators.'
    result['historical_measure_notice'] = 'The canonical_identity, mediation, euclid_or_elements_reference and jesuit_marked families inside elements/other_mathematics preserve historical lexical measures. They are not the reviewed categories and are not silently substituted for them.'
    comparison = [k for k in items if yes(k, "in_comparison_1482_1705")]
    for label, category in [("elements", "Elements"), ("other_mathematics", "other mathematical book")]:
        keys = [k for k in comparison if items[k]["bibliographic_category"] == category]
        complete = [k for k in keys if all(annotations.get((k, c)) in {"yes", "no"} for c in MEDIATION)]
        languages = sorted({language.strip() for k in keys for language in items[k]["languages"].split(",") if language.strip()})
        quarters = Counter(str(25 * (int(items[k]["year_start"]) // 25)) for k in keys if items[k]["year_start"])
        result[label] = {
            "items": len(keys), "distinct_printing_place_labels": len({r["place_id"] for r in places if r["item_id"] in keys}),
            "languages": languages, "language_count": len(languages),
            "formats": dict(sorted(Counter(items[k]["format"] or "unknown" for k in keys).items())),
            "quarter_century_start_counts": dict(sorted(quarters.items())),
            "canonical_identity": rate(keys, "claim_canonical_textual_identity"),
            "euclid_or_elements_reference": rate(keys, "euclid_or_elements"),
            "mediation": {c: rate(keys, c) for c in MEDIATION},
            "at_least_one_mediation_marker": {"count": sum(sum(yes(k, c) for c in MEDIATION) >= 1 for k in complete), "denominator": len(complete)},
            "at_least_two_mediation_markers": {"count": sum(sum(yes(k, c) for c in MEDIATION) >= 2 for k in complete), "denominator": len(complete)},
            "jesuit_marked": rate(keys, "jesuit_marked"),
        }
        if label == "elements":
            jesuit = [k for k in keys if yes(k, "jesuit_marked")]
            other = [k for k in keys if annotations.get((k, "jesuit_marked")) == "no"]
            result[label]["jesuit_comparison"] = {label: {"items": len(group), "features": {c: rate(group, c) for c in MEDIATION + ["claim_utility_practice_application", "claim_visual_material_aids", "claim_ancient_authority_restoration"]}, "formats": dict(Counter(items[k]["format"] or "unknown" for k in group))} for label, group in [("marked", jesuit), ("other", other)]}
            result[label]["jesuit_by_language"] = {language: rate([k for k in keys if language in [v.strip() for v in items[k]["languages"].split(",")]], "jesuit_marked") for language in languages}
    result["scope_counts"] = {category: sum(yes(k, "in_" + category) for k in items) for category in ["comparison_1482_1705", "elements_representatives_1482_1705", "geography_1482_1705"]}
    result["suspected_reprint_links"] = sum(bool(row["suspected_reprint_of"]) for row in items.values())
    title_pages = read("title_pages")
    result["source_evidence"] = {
        "comparison_outcomes": dict(sorted(Counter(row["source_comparison_status"] for row in title_pages).items())),
        "distributed_transcriptions": sum(bool(row["transcription_path"]) for row in title_pages),
        "distributed_images": sum(bool(row["image_path"]) for row in title_pages),
        "meaning": "Identity/available-imprint comparison; matched and corrected do not imply full diplomatic proofreading or reconstructed physical-copy provenance."
    }
    result["catalogue_inclusion_reasons"] = sum(annotations.get((k, "elements_inclusion_basis")) == "included in 'Euclid in print' catalog" for k in items)
    result["euclid_reference_types"] = dict(sorted(Counter(row["value"] for row in read("annotations") if row["category_id"] == "euclid_reference_type").items()))
    replay = json.loads((ROOT / "scripts/inputs/recovered/replay_audit.json").read_text())
    result["historical_rule_replay"] = {"predicates_checked": replay["historical_predicates_checked"], "historical_mismatches": replay["historical_predicate_mismatches"], "own_item_disagreements": len(replay["own_item_disagreements"]), "lexical_evidence_links": replay["evidence_links"]}
    citations = json.loads((ROOT / "scripts/inputs/recovered/named_reference_citations.json").read_text())
    result["named_citation_counts"] = {key: {field: row[field] for field in ["citation_count", "distinct_item_count"]} for key, row in citations.items()}
    result["outside_release_analysis_scope"] = ["Historical regional adapter-profile table", "Illustration-presence counts", "Fully disambiguated individual-adapter totals", "Chronological reprint genealogy and reviewed textual-lineage counts"]
    approved = json.loads((ROOT / "scripts/inputs/approved_classification_scheme.json").read_text())
    reviews = json.loads((ROOT / "scripts/inputs/semantic_review.json").read_text())
    eligible = {r["item_id"] for r in title_pages if r["source_comparison_status"] in {"matched", "corrected", "author_verified_text"}}
    reviewed = set(reviews["items"])
    active = {c["category_id"] for c in approved["categories"] if not c.get("provisional")}
    partial = {k for k in reviewed if any(reviews["items"][k]["decisions"][cid]["value"] == "unassessed" for cid in active)}
    assert reviewed <= eligible, "Semantic readings require verified matching title leaves"
    result["source_reviewed_semantics"] = {
        "items_reviewed": len(reviewed),
        "all_active_categories_reviewed_items": len(reviewed - partial),
        "partially_reviewed_items": len(partial),
        "eligible_matching_leaves": len(eligible),
        "image_inspected_verified_leaves": sum(r['source_comparison_status'] in {'matched','corrected'} for r in title_pages),
        "author_verified_eip_texts_without_local_image": sum(r['source_comparison_status']=='author_verified_text' for r in title_pages),
        "eligible_not_yet_reviewed": len(eligible - reviewed),
        "outside_matching_leaf_scope": len(items) - len(eligible),
        "scope": "Item-specific own-leaf agent readings under author-approved definitions and recorded author boundary decisions. Eligible coverage and outside-source scope are reported separately. These source readings remain distinct from historical lexical measures.",
        "categories": {c["category_id"]: dict(sorted(Counter(a["value"] for a in read("annotations") if a["category_id"] == "tp_" + c["category_id"]).items())) for c in approved["categories"] if not c.get("provisional")},
        "binary_category_denominators": {c["category_id"]: {
            "yes": sum(yes(k, "tp_" + c["category_id"]) for k in reviewed),
            "assessed_yes_or_no": sum(annotations.get((k, "tp_" + c["category_id"])) in {"yes", "no"} for k in reviewed),
            "uncertain": sum(annotations.get((k, "tp_" + c["category_id"])) == "uncertain" for k in reviewed),
            "unassessed_in_retained_corpus": sum(annotations.get((k, "tp_" + c["category_id"]), "unassessed") == "unassessed" for k in items),
        } for c in approved["categories"] if not c.get("provisional") and c["category_id"] != "euclid_relation"},
        "method_policy": "Both categories are active under approved-2. Symbolic language is explicitly broad, including terminology signs/abbreviations, without necessarily asserting algebraic proof procedures. Use category-specific yes/no denominators; report uncertainty and missing-source coverage separately. Rates describe the stated assessed corpus."
    }
    result["reviewed_comparison"] = {
        label: {c['category_id']: rate(keys, 'tp_' + c['category_id']) for c in approved['categories'] if c['category_id'] != 'euclid_relation'}
        for label, keys in [('elements', [k for k in comparison if items[k]['bibliographic_category']=='Elements']),
                            ('other_mathematics', [k for k in comparison if items[k]['bibliographic_category']=='other mathematical book'])]
    }
    element_keys=[k for k in comparison if items[k]['bibliographic_category']=='Elements']
    result["reviewed_jesuit_comparison"] = {
        label: {'group_items':len(keys), 'categories':{c['category_id']:rate(keys,'tp_'+c['category_id']) for c in approved['categories'] if c['category_id']!='euclid_relation'}}
        for label, keys in [('explicit_mention',[k for k in element_keys if yes(k,'tp_jesuit_affiliation')]),
                            ('no_explicit_mention',[k for k in element_keys if annotations.get((k,'tp_jesuit_affiliation'))=='no'])]
    }
    result['reviewed_jesuit_group_coverage']=dict(Counter(annotations.get((k,'tp_jesuit_affiliation'),'unassessed') for k in element_keys))
    expected = json.loads((ROOT / "scripts/inputs/item_merges.json").read_text())["expected_populations"]
    assert result["elements"]["items"] + result["other_mathematics"]["items"] == expected["in_comparison_1482_1705"]
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
