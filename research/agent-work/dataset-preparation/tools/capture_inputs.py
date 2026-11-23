#!/usr/bin/env python3
"""Freeze selected research inputs and separately sourced primary evidence.

Maintainer-only import; normal package validation/reproduction does not need the
original checkout. Existing snapshots are never replaced without --replace.
"""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[4] / 'dataset'
REPOSITORY = PACKAGE.parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def first_year(value):
    match = re.search(r"\d{4}", value)
    return int(match[0]) if match else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--manuscript", type=Path, required=True, help="External manuscript main.tex")
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    output = PACKAGE / "scripts/inputs/research_inputs.json"
    if output.exists() and not args.replace:
        parser.error("Snapshot exists; deliberate refresh requires --replace.")
    local = REPOSITORY / "research/data"
    external = args.source_root / "ocrflow/store/items_metadata"
    source_paths = {
        "items": local / "metadata/items_print.csv",
        "elements": local / "metadata/metadata_elements_print.csv",
        "features": local / "analysis_ready/title_page_corpus.csv",
        "ecology": local / "analysis_ready/elements_ecology.csv",
        "mapping": local / "raw/title_page_to_subject_representative_map.csv",
        "transcriptions": external / "paratext_transcriptions.csv",
        "source_copies": external / "shelfmarks.csv",
        "corpus_memberships": external / "corpuses.csv",
        "related_items": external / "items_print_elements_or_selected_studies.csv",
        "reprint_clusters": external / "clusters.csv",
        "cluster_items": external / "cluster_items.csv",
        "manuscript": args.manuscript.resolve(),
        "geography_keys": local / "base_keys/title_page_elements_print_geography_keys.txt",
    }
    rows = {name: read(path) for name, path in source_paths.items() if path.suffix == ".csv"}
    metadata = {r["key"]: r for r in rows["items"]}
    ecology = {r["classification_key"]: r for r in rows["ecology"]}
    comparison = {k for k, r in ecology.items() if (y := first_year(r["year"])) is not None and 1482 <= y <= 1705}
    elements = {k for k, r in ecology.items() if k in comparison and r["is_metadata_elements_representative"] == "True"}
    geography = {k for k in source_paths["geography_keys"].read_text().splitlines()
                 if (y := first_year(metadata[k]["year"])) is not None and 1482 <= y <= 1705}
    selected = comparison | elements | geography
    features = ["action_verbs", "audience", "base_content", "bound_with", "bound_with_minimal", "content_description",
                "date_in_imprint", "dedicatee_name", "description_of_euclid", "destination_language", "edition_details",
                "editor_description", "editor_name", "educational_authorities_references", "elements_designation",
                "enriched_with", "institutions", "location_in_imprint", "origin_language", "printing_privilege",
                "publisher_in_imprint", "references_to_euclid"]
    semantic = [c for c in next(iter(ecology.values()))
                if c.startswith(("aud_", "inst_", "role_", "pat_", "claim_")) and c != "claim_completeness_totality_system"]
    semantic += ["jesuit_religious", "euclid_or_elements"]
    item_fields = ["key", "short_title", "year", "language", "format", "ustc_id", "notes", "city", "author_or_editor"]
    frozen_elements = {r["key"]: {c: r[c] for c in ["elements_books", "wardhaugh_classification"]} for r in rows["elements"] if r["key"] in selected}
    source_copies = []
    reprint_pairs = {}
    for cluster in rows["reprint_clusters"]:
        if cluster["type"] != "reprint":
            continue
        members = sorted({r["item_key"] for r in rows["cluster_items"] if r["cluster_key"] == cluster["key"]})
        if len(members) == 2 and set(members) <= selected:
            reprint_pairs[cluster["key"]] = members
    media = args.source_root / "ocrflow/store/data/tps/imgs"
    for row in rows["source_copies"]:
        if row["key"] not in selected:
            continue
        keep = {c: row[c] for c in ["key", "volume", "scan", "title_page_img", "shelf_mark", "copyright", "note"]}
        keep["image_available"] = bool(row["title_page_img"] and (media / Path(row["title_page_img"]).name).is_file())
        source_copies.append(keep)
    appendix = source_paths["manuscript"].read_text().split("\\section*{Appendix A:")[1].split("\\section*{Appendix B:")[0]
    definitions = [(label, definition) for label, definition in re.findall(r"^([^\\\n][^\n]*?) & (.+?) \\\\" , appendix, re.M) if label != "Feature"]
    result = {
        "snapshot_date": "2026-11-21",
        "scope": {"comparison_1482_1705": sorted(comparison), "elements_representatives_1482_1705": sorted(elements), "geography_1482_1705": sorted(geography)},
        "items": {k: {c: metadata[k][c] for c in item_fields} for k in sorted(selected)},
        "elements": frozen_elements,
        "features": {r["title_page_key"]: {c: r[c] for c in features} for r in rows["features"] if r["title_page_key"] in selected},
        "ecology": {k: {c: r[c] for c in semantic} for k, r in ecology.items() if k in selected},
        "representative_content": {k: {c: r[c] for c in ["is_metadata_elements_representative", "metadata_elements_title_page_keys", "elements_books"]} for k, r in ecology.items() if k in selected},
        "mapping": {r["title_page_key"]: r["classification_key"] for r in rows["mapping"] if r["title_page_key"] in selected and r["classification_key"] in selected},
        "transcriptions": {r["key"]: {c: r[c] for c in ["title", "imprint"]} for r in rows["transcriptions"] if r["key"] in selected},
        "source_copies": source_copies,
        "corpus_memberships": {r["key"]: [v.strip() for v in r["study"].split(",") if v.strip()] for r in rows["corpus_memberships"] if r["key"] in selected},
        "related_items": {r["key"]: r["reprint_of"].strip() for r in rows["related_items"] if r["key"] in selected and r["reprint_of"].strip()},
        "reprint_pairs": reprint_pairs,
        "appendix_a": definitions,
    }
    provenance = {"snapshot_date": result["snapshot_date"], "sources": []}
    for name, path in source_paths.items():
        is_local = path.is_relative_to(REPOSITORY)
        is_external = path.is_relative_to(args.source_root)
        provenance["sources"].append({
            "name": name,
            "origin": "euclid-title-pages-research" if is_local else "elements-dh" if is_external else "external-manuscript",
            "path": str(path.relative_to(REPOSITORY) if is_local else path.relative_to(args.source_root) if is_external else path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "purpose": "Frozen research input" if is_local else "Additive primary-evidence import; no replacement of frozen analytical metadata",
        })
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    (output.parent / "provenance.json").write_text(json.dumps(provenance, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"items": len(selected), "comparison": len(comparison), "retained_elements": len(elements), "geography": len(geography), "transcriptions": len(result["transcriptions"]), "source_copies": len(source_copies)}))


if __name__ == "__main__":
    main()
