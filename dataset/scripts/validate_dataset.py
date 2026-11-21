#!/usr/bin/env python3
"""Validate schemas, relationships, evidence offsets, assets and memberships."""
import csv
import datetime
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from model import ENUMS, FOREIGN, PRIMARY, TABLES
from historical_rules import evaluate, evidence_fields, eight_way

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_path(value):
    path = (ROOT / value).resolve()
    require(path.is_relative_to(ROOT), "Path escapes package: " + value)
    return path


def main():
    package = json.loads((ROOT / "datapackage.json").read_text())
    resources = {r["name"]: r for r in package["resources"]}
    require(set(resources) == set(TABLES), "Unexpected or missing data resources")
    data = {}
    indexes = {}
    for name, fields in TABLES.items():
        path = ROOT / "data" / (name + ".csv")
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            require(reader.fieldnames == fields, name + ": header differs from schema")
            rows = list(reader)
        keys = set()
        for row in rows:
            require(set(row) == set(fields) and None not in row.values(), name + ": malformed CSV row")
            pk = tuple(row[field] for field in PRIMARY[name])
            require(all(pk), name + ": empty primary key")
            require(pk not in keys, name + ": duplicate primary key " + str(pk))
            keys.add(pk)
            for field, value in row.items():
                if not value:
                    continue
                if field in ENUMS:
                    require(value in ENUMS[field], name + ": invalid " + field + "=" + value)
                if field in {"year_start", "year_end", "segment_order", "start_offset", "end_offset"}:
                    require(value.isdigit(), name + ": invalid integer " + value)
                if field == "rights_checked_date":
                    datetime.date.fromisoformat(value)
        data[name] = rows
        indexes[name] = {field: {r[field] for r in rows} for field in fields}
        resource = resources[name]
        require(resource["x-row-count"] == len(rows), name + ": incorrect row count")
        require(resource["hash"] == "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(), name + ": hash mismatch")
        require(resource["bytes"] == path.stat().st_size, name + ": size mismatch")
        require([r["name"] for r in resource["schema"]["fields"]] == fields, name + ": descriptor schema mismatch")
        require(resource["schema"]["foreignKeys"] == FOREIGN[name], name + ": descriptor foreign keys mismatch")
    for name, links in FOREIGN.items():
        for link in links:
            field = link["fields"][0]
            target = link["reference"]
            values = indexes[target["resource"]][target["fields"][0]]
            for row in data[name]:
                require(not row[field] or row[field] in values, name + ": broken foreign key " + field + "=" + row[field])
    schemes = {r["category_id"]: r for r in data["classification_scheme"]}
    source_cache = {}
    title_pages = {r["item_id"]: r for r in data["title_pages"]}
    require(indexes["items"]["item_id"] == indexes["title_pages"]["item_id"], "Item/title-page keys differ")
    for row in data["items"]:
        require(not row["year_start"] or int(row["year_start"]) <= int(row["year_end"]), "Invalid year range: " + row["item_id"])
        require(row["year_start"] and 1482 <= int(row["year_start"]) <= int(row["year_end"]) <= 1705, "Item outside finalized date scope: " + row["item_id"])
        require(not row["reprint_of"] or row["reprint_of"] != row["item_id"], "Self-reprint relationship")
    require(len(data["items"]) == 845, "Finalized item population changed")
    require(indexes["persons"]["person_id"] == indexes["item_persons"]["person_id"], "Unused person records remain")
    require(indexes["places"]["place_id"] == indexes["item_places"]["place_id"], "Unused place records remain")
    require(not ({"Firenze", "Louvain"} & indexes["places"]["preferred_name"]), "Unnormalized place identities remain")
    items = {r["item_id"]: r for r in data["items"]}
    for key, year in [("London_1680–81", "1680"), ("Mainz_1611_1612", "1611"), ("bib-248", "1491")]:
        require(items[key]["year_start"] == items[key]["year_end"] == year, "Author-selected date not applied: " + key)
        require("Source date" in items[key]["notes"], "Source-date note missing: " + key)
    require(items["Rome_1679"]["bibliographic_category"] == "Elements" and not items["Rome_1679"]["elements_books"], "Borelli author decision not applied")
    for key in ["RH6KEE", "1QQS64"]:
        require(items[key]["bibliographic_category"] == "other mathematical book", "Stevin author decision not applied")
    require(items["Alcala_1637"]["languages"] == "Spanish", "Carducci author decision not applied")
    for row in data["annotations"]:
        category = schemes[row["category_id"]]
        require(category["applies_to"] == "item", "Annotation uses segment-only category")
        values = json.loads(category["allowed_values"])
        require(not values or row["value"] in values, "Invalid annotation value: " + row["annotation_id"])
        reference = row["source_reference"]
        if "#" in reference:
            source, pointer = reference.split("#", 1)
            if source not in source_cache:
                source_cache[source] = json.loads(local_path(source).read_text())
            node = source_cache[source]
            for token in pointer.lstrip("/").split("/"):
                node = node[token.replace("~1", "/").replace("~0", "~")]
    for row in data["segments"]:
        require(schemes[row["category_id"]]["applies_to"] == "segment", "Segment uses item-only category")
        require(row["start_offset"] != "" and row["end_offset"] != "", "Unaligned extraction exported as a segment")
        require(" | " not in row["text"], "Joined historical extraction exported as continuous text")
        if row["start_offset"]:
            tp = title_pages[row["item_id"]]
            require(bool(tp["transcription_path"]), "Offsets without distributed transcription")
            text = local_path(tp["transcription_path"]).read_text()
            require(text[int(row["start_offset"]):int(row["end_offset"])] == row["text"], "Incorrect evidence offsets: " + row["segment_id"])
    segments = {r["segment_id"]: r for r in data["segments"]}
    annotations = {r["annotation_id"]: r for r in data["annotations"]}
    recovered_dir = ROOT / "scripts/inputs/recovered"
    rules = json.loads((recovered_dir / "rules.json").read_text())["rules"]
    historical = json.loads((recovered_dir / "representative_features.json").read_text())
    snapshot = json.loads((ROOT / "scripts/inputs/research_inputs.json").read_text())
    # Independently verify every linked lexical trigger against the recovered
    # field restrictions and pattern; a same-item match alone is insufficient.
    from build_dataset import FEATURE_MAP
    inverse_features = {category: field for field, category in FEATURE_MAP.items()}
    for row in data["annotation_evidence"]:
        segment = segments[row["segment_id"]]
        annotation = annotations[row["annotation_id"]]
        key, cid = annotation["item_id"], annotation["category_id"]
        require(segment["item_id"] == key, "Evidence crosses items")
        require(annotation["value"] == "yes", "Positive trigger linked to non-positive annotation")
        candidates = [rules[cid]] if cid in rules else [rules[c] for c in ["inst_jesuit", "jesuit_religious"]] if cid == "jesuit_marked" else []
        field = inverse_features[segment["category_id"]]
        require(any(field in rule["fields"] and evaluate(rule, {field: segment["text"]}) for rule in candidates), "Evidence span does not trigger the documented predicate")
    checked = 0
    for row in data["annotations"]:
        if row["category_id"] in rules and row["item_id"] in historical:
            require(evaluate(rules[row["category_id"]], historical[row["item_id"]]) == (row["value"] == "yes"), "Recovered historical predicate changed")
            checked += 1
    full_checked = 0
    for key, fields in historical.items():
        for cid, rule in rules.items():
            if cid in snapshot["ecology"].get(key, {}):
                require(evaluate(rule, fields) == (snapshot["ecology"][key][cid] == "True"), "Historical source replay changed")
                full_checked += 1
    require(full_checked == 30856, "Historical source replay population changed")
    case_rows = list(csv.DictReader((recovered_dir / "euclid_reference_cases.csv").open()))
    require(len(case_rows) == 78 and all(eight_way(row) == row["euclid_outside_elements_route"] for row in case_rows), "Historical eight-way heuristic not reproduced")
    types = [r for r in data["annotations"] if r["category_id"] == "euclid_reference_type"]
    require(len(types) == sum(bool(title_pages[row["classification_key"]]["transcription_path"]) for row in case_rows), "Recovered types exported without title-page text or missing for text-bearing items")
    items_by_key = {r["item_id"]: r for r in data["items"]}
    require(all(items_by_key[r["item_id"]]["bibliographic_category"] == "other mathematical book" for r in types), "Recovered outside-Elements types applied to Elements item")
    used_media = set()
    comparison = json.loads((ROOT / "scripts/inputs/source_comparison.json").read_text())
    require(set(comparison["items"]) == set(title_pages), "Incomplete source-comparison inventory")
    for row in data["title_pages"]:
        review = comparison["items"][row["item_id"]]
        require(row["source_comparison_status"] == review["status"], "Source-comparison outcome differs from review record")
        if review["status"] in {"conflicting", "missing_transcription", "absent"}:
            require(not row["transcription_path"] and not row["image_path"], "Unresolved or absent title-page evidence exported")
        if "transcription" in review:
            require(local_path(row["transcription_path"]).read_text() == review["transcription"] + "\n", "Source-based transcription correction not applied")
        if row["title_page_status"] == "absent" or not row["transcription_path"]:
            require(not any(r["item_id"] == row["item_id"] for r in data["segments"]), "Segments exported without title-page text")
            require(not any(r["item_id"] == row["item_id"] and not r["category_id"].startswith("in_") and r["category_id"] != "elements_inclusion_basis" for r in data["annotations"]), "Title-page classification exported for unassessed item")
        for field in ["image_path", "transcription_path"]:
            if row[field]:
                require(local_path(row[field]).is_file(), "Missing media file: " + row[field])
                used_media.add(row[field])
        if row["image_path"]:
            require(row["image_redistribution_status"] == "permitted", "Uncleared image distributed: " + row["item_id"])
            copies = [r for r in data["title_page_sources"] if r["item_id"] == row["item_id"] and r["source_id"] in row["notes"]]
            require(len(copies) == 1 and copies[0]["image_redistribution_status"] == "permitted", "Image permission not tied to a specific source copy")
    present_media = {p.relative_to(ROOT).as_posix() for folder in ["sources/images", "sources/transcriptions"] for p in (ROOT / folder).glob("*") if p.is_file()}
    require(present_media == used_media, "Missing or unreferenced distributed media")
    for asset in package["x-assets"]:
        path = local_path(asset["path"])
        require(path.is_file(), "Missing asset: " + asset["path"])
        require(asset["hash"] == "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(), "Asset hash mismatch: " + asset["path"])
    memberships = {(r["item_id"], r["category_id"]): r["value"] for r in data["annotations"]}
    for category, expected in [("in_comparison_1482_1705", 812), ("in_geography_1482_1705", 291), ("in_elements_representatives_1482_1705", 260)]:
        actual = sum(memberships.get((key, category)) == "yes" for key in indexes["items"]["item_id"])
        require(actual == expected, category + ": population changed")
    for key, row in items.items():
        expected = memberships[(key, "in_comparison_1482_1705")] == "yes" and row["bibliographic_category"] == "Elements"
        require((memberships[(key, "in_elements_representatives_1482_1705")] == "yes") == expected, "Elements membership differs from item category")
    require(memberships[("1QQS64", "in_geography_1482_1705")] == "no", "Stevin remains in Elements geography")
    require(not any("bibliography_keys" in TABLES[t] or "translation_en" in TABLES[t] for t in TABLES), "Excluded columns reintroduced")
    require(package["licenses"][0]["name"] == "CC-BY-4.0" and package["x-code-license"]["name"] == "MIT", "Licence split differs from author instruction")
    print("Validated 14 CSV schemas, keys, category values, offsets, media rights, checksums, curated populations, 30,856 historical predicates, 78 recovered types and all lexical evidence links.")


if __name__ == "__main__":
    main()
