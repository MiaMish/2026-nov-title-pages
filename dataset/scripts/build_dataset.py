#!/usr/bin/env python3
"""Build tabular resources from the bundled selected-input snapshot."""
import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
from model import DESCRIPTIONS, ENUMS, FIELD_NOTES, FOREIGN, PRIMARY, TABLES
from historical_rules import evaluate, evidence_fields
from align_segments import locate

ROOT = Path(__file__).resolve().parents[1]
INPUT = "scripts/inputs/research_inputs.json"


def ident(prefix, *values):
    return prefix + "_" + hashlib.sha256(json.dumps(values, ensure_ascii=False).encode()).hexdigest()[:16]


def ref(section, key):
    escaped = key.replace("~", "~0").replace("/", "~1")
    return INPUT + "#/" + section + "/" + escaped


def clean(value):
    value = value.strip()
    return "" if value in {"-", "–", "—"} else value


def rights(statement):
    """Interpret the specific recorded copy, never another copy's permissions."""
    normalized = statement.strip().lower()
    urls = re.findall(r"https?://[^\s]+", statement)
    url = next((u for u in urls if "creativecommons.org" in u or "rightsstatements.org" in u), "")
    if normalized in {"public domain", "public domain mark", "public domain mark 1.0", "no copyright"}:
        return "permitted", url, "Explicit public-domain/no-copyright source-copy metadata."
    if "creativecommons.org/publicdomain/mark/1.0" in normalized and not any(s in normalized for s in ["google", "non-commercial", "unknown"]):
        return "permitted", url, "Explicit Public Domain Mark in source-copy metadata."
    if normalized == "cc by 4.0 (noscemus)":
        return "permitted", "https://creativecommons.org/licenses/by/4.0/", "Explicit CC BY 4.0 metadata; attribute NOSCEMUS and the linked source; file copied unchanged."
    if any(s in normalized for s in ["non-commercial", "commercial use", "noc-nc", "google", "proquest", "eebo"]):
        return "unclear", url, "Restricted or qualified source metadata; image not cleared for inclusion in this package."
    return "unclear", url, "No unambiguous redistribution permission recorded for this source copy."


FEATURE_MAP = {
    "base_content": "base_content", "content_description": "base_content_description",
    "editor_name": "adapter_attribution", "editor_description": "adapter_description",
    "dedicatee_name": "patronage_dedication", "edition_details": "item_statement",
    "bound_with_minimal": "bound_with_minimal", "bound_with": "bound_with",
    "references_to_euclid": "euclid_references", "educational_authorities_references": "other_educational_authorities",
    "description_of_euclid": "euclid_description", "origin_language": "explicit_source_language",
    "destination_language": "explicit_target_language", "action_verbs": "verbs", "audience": "intended_audience",
    "elements_designation": "elements_designation", "institutions": "institutions",
    "enriched_with": "enriched_with", "date_in_imprint": "date_in_imprint",
    "publisher_in_imprint": "publisher_in_imprint", "location_in_imprint": "place_in_imprint",
    "printing_privilege": "publishing_privileges",
}

CLAIMS = {
    "claim_canonical_textual_identity": ("Canonical textual identity", "Naming Euclid, the Elements, numbered books, or an authoritative textual corpus."),
    "claim_method_demonstration_order": ("Method, demonstration or order", "An advertised method, demonstration, or ordering of the mathematical material."),
    "claim_accessibility_clarity_pedagogy": ("Accessibility, clarity or pedagogy", "Advertised accessibility, clarity, ease, or pedagogical presentation."),
    "claim_utility_practice_application": ("Utility, practice or application", "Advertised usefulness, practical application, or professional operation."),
    "claim_correction_revision_accuracy": ("Correction, revision or accuracy", "Advertised correction, revision, or improvement of accuracy."),
    "claim_augmentation_enrichment_composition": ("Augmentation, enrichment or composition", "Advertised additions, enrichment, or composition with further material."),
    "claim_translation_vernacularization_transfer": ("Translation or linguistic transfer", "Advertised translation, vernacularization, or language transfer."),
    "claim_ancient_authority_restoration": ("Ancient authority or restoration", "Broad retained marker combining ancient textual authority and restoration; not a measure of philological restoration alone."),
    "claim_novelty_modernity_invention": ("Novelty, modernity or invention", "Advertised novelty, modernity, or invention."),
    "claim_visual_material_aids": ("Visual or material aids", "Advertised visual or material aids; does not establish illustration presence on the title page."),
    "claim_selection_extraction_abridgment": ("Selection, extraction or abridgment", "Advertised selection, extraction, abridgment, or contraction; not every expression of brevity."),
}


def build(args):
    snapshot = json.loads((ROOT / INPUT).read_text())
    curation = json.loads((ROOT / "scripts/inputs/curation.json").read_text())
    source_evidence = json.loads((ROOT / "scripts/inputs/source_evidence.json").read_text())
    comparison = json.loads((ROOT / "scripts/inputs/source_comparison.json").read_text())
    recovered_path = "scripts/inputs/recovered/"
    recovered = json.loads((ROOT / recovered_path / "rules.json").read_text())
    recovered_types = json.loads((ROOT / recovered_path / "euclid_reference_types.json").read_text())
    representative_features = json.loads((ROOT / recovered_path / "representative_features.json").read_text())
    previous_assets = json.loads((ROOT / "datapackage.json").read_text()).get("x-assets", []) if (ROOT / "datapackage.json").exists() else []
    tables = {name: [] for name in TABLES}
    scheme = tables["classification_scheme"]
    category_ids = set()

    def category(cid, group, label, definition, value_type="boolean", allowed=None, rule=None):
        if cid in category_ids:
            return
        category_ids.add(cid)
        scheme.append(dict(category_id=cid, category_group=group, label=label, definition=definition,
                           applies_to="segment" if group == "segmentation" else "item", value_type=value_type,
                           allowed_values=json.dumps(allowed if allowed is not None else (["yes", "no", "unknown"] if value_type == "boolean" else [])),
                           decision_rule=rule or "Import the literal decision from the retained analysis matrix. The full historical tagging algorithm was not preserved; this is a retained interpretation, not a new assessment."))

    for label, definition in snapshot["appendix_a"]:
        cid = re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")
        if cid == "edition_statement":
            cid, label = "item_statement", "Item statement"
        definition = re.sub(r"\\(?:emph|textit)\{([^}]+)\}", r"\1", definition)
        category(cid, "segmentation", label, definition, "text", rule="Use the Appendix A definition, restricted to uniquely aligned literal title-page spans. Category assignments remain unverified retained interpretations. Overlapping categories are permitted; absent rows do not establish assessed absence. Bound With means advertised accompanying works, not demonstrated physical binding.")
    for cid, label, definition in [
        ("explicit_source_language", "Explicit source language", "Title-page wording naming the claimed source language; a specific component of Explicit Language References."),
        ("explicit_target_language", "Explicit target language", "Title-page wording naming the claimed target language; a specific component of Explicit Language References."),
        ("bound_with_minimal", "Minimal bound-with designation", "Retained extraction field naming additional bound-with material in minimal form."),
    ]:
        category(cid, "segmentation", label, definition, "text", rule="Use only uniquely aligned literal spans from the retained extraction. Source and target language concern advertised linguistic transfer, not bibliographic language. Bound-with fields describe advertised accompanying works, not verified physical binding or complete contents.")
    mediation = {"claim_method_demonstration_order", "claim_translation_vernacularization_transfer", "claim_correction_revision_accuracy", "claim_augmentation_enrichment_composition", "claim_selection_extraction_abridgment"}
    for cid, (label, definition) in CLAIMS.items():
        category(cid, "mediating_acts" if cid in mediation else "intellectual_positioning", label, definition)
    social_columns = sorted({c for row in snapshot["ecology"].values() for c in row if c.startswith(("aud_", "inst_", "role_", "pat_"))})
    prefixes = {"aud": "Intended audience", "inst": "Institutional reference", "role": "Adapter role", "pat": "Patronage"}
    for cid in social_columns:
        prefix, remainder = cid.split("_", 1)
        label = prefixes[prefix] + ": " + remainder.replace("_", " ")
        category(cid, "social_institutional", label, "Retained title-page marker for " + label.lower() + ". Keep audience, institutional reference, role, and patronage distinct.")
    category("jesuit_religious", "social_institutional", "Jesuit/religious wording", "Earlier retained broad religious marker used alongside inst_jesuit in the retained Jesuit analysis.")
    category("jesuit_marked", "social_institutional", "Legacy Jesuit/religious marker", "Union of inst_jesuit and jesuit_religious, reproducing the retained analysis. The recovered lexical rules can match non-Jesuit religious wording; this is not a reviewed census of Jesuit affiliation, authors or educational use.", rule="yes if either retained marker is True; no if both are False; unknown otherwise. Supporting links identify lexical triggers, not independently validated Jesuit identity.")
    category("euclid_or_elements", "named_references", "Euclid or Elements reference", "Retained marker for a title-page reference to Euclid or the Elements.")
    for cid, label in [("has_clavius_reference", "Clavius reference"), ("has_commandino_reference", "Commandino reference")]:
        category(cid, "named_references", label, "Explicit named reference on the title page; does not by itself establish following a particular version.", rule="Assess the transcription and link explicit supporting segments. No automatic name-search decisions are exported.")
    for cid, label, definition in [
        ("brevity", "Brevity", "An explicit intellectual priority of brevity; distinct from selection of content."),
        ("philological_restoration", "Philological restoration", "An explicit claim to recover or restore a textual tradition; narrower than ancient authority."),
        ("symbolic_method", "Symbolic method", "An explicit claim to employ symbolic notation or a symbolic method."),
        ("algebraic_method", "Algebraic method", "An explicit claim to employ algebraic reasoning or demonstrations."),
        ("institutional_audience", "Institutional audience", "An institution explicitly designated as an intended recipient or setting of use."),
        ("adapter_institutional_affiliation", "Adapter institutional affiliation", "An institutional affiliation explicitly attached to the adapter's credentials."),
    ]:
        category(cid, "social_institutional" if "institution" in cid else "intellectual_positioning", label, definition, rule="Assess and document the relevant title-page wording; no unsupported decisions are exported.")
    bridge_types = ["Other Euclid/Elements reference", "Mixed mathematical system with Euclidean geometry", "Euclidean practical geometry / measurement", "Selected Euclidean book/proposition extract", "New/reformed Elements-like geometry", "Visual/spatial arts using Euclidean geometry", "Applied Euclid as encyclopedic program", "Euclidean corpus beyond the Elements"]
    category("euclid_reference_type", "historical_categorization", "Type of non-Elements Euclid reference", "Recovered provisional eight-way heuristic for the 78 comparison reference items; not a documented human-reviewed typology.", "enum", bridge_types, "Recovered historical keyword rules search the case-table metadata, subject labels and title-page evidence; later matches override earlier matches. See scripts/inputs/recovered/rules.json, eight_way command. Assignments are retained_unverified; do not substitute the report's overlapping bridge-route scheme.")
    category("elements_inclusion_basis", "historical_categorization", "Elements inclusion basis", "Documented rationale for including an item as Elements, including exceptions to published catalogues.", "text", rule="For items tagged origin_eip_csv in the imported corpus metadata, record included in 'Euclid in print' catalog. Otherwise require a separately documented inclusion rationale; absence of the tag is not proof of absence from the catalogue.")
    scope_labels = {
        "comparison_1482_1705": "Comparison representatives, 1482–1705",
        "elements_representatives_1482_1705": "Elements representatives, 1482–1705",
        "geography_1482_1705": "Elements print-geography items, 1482–1705",
    }
    for scope, label in scope_labels.items():
        category("in_" + scope, "analysis_membership", label, "Explicit membership in " + label.lower() + ".", rule="Start with the frozen selected membership and apply documented author item categorizations. Elements-only scopes exclude items corrected to other mathematical book. Period filtering uses the author-selected year where supplied, otherwise the first four-digit year; undated items are excluded.")
    for entry in scheme:
        cid = entry["category_id"]
        if cid in recovered["rules"]:
            rule = recovered["rules"][cid]
            entry["decision_rule"] = "Recovered lexical rule: " + recovered_path + "rules.json#/rules/" + cid + ". Fields: " + ", ".join(rule["fields"]) + "; normalization: " + rule["normalization"] + "; patterns: " + json.dumps(rule["patterns"], ensure_ascii=False) + ". Reproduces historical representative-level decisions; not a human semantic review."
    for entry in scheme:
        if entry["category_id"] == "claim_canonical_textual_identity":
            entry["definition"] += " Operationally the historical rule also matches generic geometry and principles vocabulary; it is broader than explicit Euclid/book identity."
        if entry["category_id"] == "claim_translation_vernacularization_transfer":
            entry["definition"] += " The lexical rule can trigger on language names alone, without an explicit translation verb."
        if entry["category_id"] == "pat_named_private_patron":
            entry["definition"] = "Any nonempty normalized dedication/patronage field; the historical variable name does not establish private patronage."

    def annotation(key, cid, value, method, reference, reviewed="retained_unverified"):
        tables["annotations"].append(dict(annotation_id=ident("ann", key, cid), item_id=key, category_id=cid,
                                          value=value, method=method, source_reference=reference, review_status=reviewed, notes=""))

    format_map = {"2": "Folio", "4": "Quarto", "6": "Sexto", "8": "Octavo", "12": "Duodecimo", "18": "Octodecimo"}
    persons, places = {}, {}
    counts = defaultdict(int)
    for key, row in sorted(snapshot["items"].items()):
        dates = re.findall(r"\d{4}", row["year"])
        date_decision = curation["date_decisions"].get(key)
        if date_decision:
            dates = [str(date_decision["year"])]
        languages = list(dict.fromkeys(s.strip().capitalize() for s in row["language"].split(",") if s.strip()))
        notes = row["notes"].strip()
        representative = snapshot["representative_content"].get(key, {})
        is_elements = representative.get("is_metadata_elements_representative") == "True" if representative else key in snapshot["elements"]
        coverage = representative.get("elements_books", "") if is_elements and representative else snapshot["elements"].get(key, {}).get("elements_books", "")
        decision = curation["item_decisions"].get(key, {})
        if "bibliographic_category" in decision:
            is_elements = decision["bibliographic_category"] == "Elements"
        if "elements_books" in decision:
            coverage = decision["elements_books"]
        if "languages" in decision:
            languages = decision["languages"]
        if decision.get("note"):
            notes = (notes + "\n" if notes else "") + decision["note"]
        if date_decision:
            notes = (notes + "\n" if notes else "") + date_decision["note"]
        elif len(dates) > 1:
            notes = (notes + "\n" if notes else "") + "Recorded date: " + row["year"] + "; the source does not distinguish a publication span from date alternatives."
        related = snapshot["related_items"].get(key, "")
        if not related:
            pairs = [(cid, members) for cid, members in snapshot["reprint_pairs"].items() if key in members]
            candidates = {member for _, members in pairs for member in members if member != key}
            if len(candidates) == 1:
                related = next(iter(candidates))
                notes = (notes + "\n" if notes else "") + "Related-item link from explicit two-member reprint cluster " + ", ".join(cid for cid, _ in pairs) + "; no chronological direction implied."
        if related and related not in snapshot["items"]:
            notes = (notes + "\n" if notes else "") + "Source metadata records a related reprint item outside this dataset: " + related + "."
        tables["items"].append(dict(item_id=key, short_title=clean(row["short_title"]), year_start=dates[0] if dates else "",
                                    year_end=dates[-1] if dates else "", ustc_id=clean(row["ustc_id"]),
                                    bibliographic_category="Elements" if is_elements else "other mathematical book",
                                    format=format_map.get(row["format"], ""), languages=", ".join(languages),
                                    elements_books=coverage, reprint_of=related if related in snapshot["items"] else "", notes=notes))
        for scope, members in snapshot["scope"].items():
            member = key in members
            if scope == "elements_representatives_1482_1705":
                member = key in snapshot["scope"]["comparison_1482_1705"] and is_elements
            if scope == "geography_1482_1705":
                member = member and is_elements
            reference = ref("scope", scope)
            method = "frozen_membership"
            if member != (key in members):
                method = "author_curation"
                reference = "scripts/inputs/curation.json#/item_decisions/" + key.replace("~", "~0").replace("/", "~1")
            annotation(key, "in_" + scope, "yes" if member else "no", method, reference,
                       "reviewed" if method == "author_curation" else "retained_unverified")
        if is_elements and "origin_eip_csv" in snapshot["corpus_memberships"].get(key, []):
            annotation(key, "elements_inclusion_basis", "included in 'Euclid in print' catalog", "corpus_metadata", ref("corpus_memberships", key))
        if key in recovered_types:
            value = next(label for label in bridge_types if label.lower() == recovered_types[key]["value"].lower())
            annotation(key, "euclid_reference_type", value, "recovered_heuristic", recovered_path + "euclid_reference_types.json#/" + key)
        for cid, value in snapshot["ecology"].get(key, {}).items():
            annotation(key, cid, {"True": "yes", "False": "no"}.get(value, "unknown"), "retained_matrix", ref("ecology", key))
        if key in snapshot["ecology"]:
            markers = [snapshot["ecology"][key].get(c) for c in ["inst_jesuit", "jesuit_religious"]]
            value = "yes" if "True" in markers else "no" if markers == ["False", "False"] else "unknown"
            annotation(key, "jesuit_marked", value, "derived_union", ref("ecology", key))

        raw_people = row["author_or_editor"].strip()
        profile = ident("profile", raw_people) if raw_people else ""
        for name in dict.fromkeys(s.strip() for s in re.split(r"\s*(?:,|;|\band\b|\bet\b|&)\s*", raw_people) if s.strip()):
            pid = ident("person", unicodedata.normalize("NFC", name))
            persons[pid] = dict(person_id=pid, preferred_name=name, identification_note="Literal frozen bibliographic name; authority disambiguation not established.")
            tables["item_persons"].append(dict(item_id=key, person_id=pid, relationship_type="adapter", name_as_recorded=name,
                                               role_as_recorded="", adapter_profile_id=profile, adapter_profile_label=raw_people,
                                               evidence_segment_id="", source_reference=ref("items", key), review_status="unreviewed", notes="Bibliographic author/editor association; exact historical role not inferred."))
        for name in dict.fromkeys(s.strip() for s in row["city"].split(",") if s.strip()):
            canonical_name = curation["place_aliases"].get(name, name)
            pid = ident("place", unicodedata.normalize("NFC", canonical_name))
            places[pid] = dict(place_id=pid, preferred_name=canonical_name, identification_note="Frozen printing-place name with author-approved aliases normalized; historical region assignments not inferred.")
            tables["item_places"].append(dict(item_id=key, place_id=pid, relationship_type="printing_place", place_as_recorded=name, source_reference=ref("items", key), notes=""))

    grouped_sources = defaultdict(list)
    for row in snapshot["source_copies"]:
        key = row["key"]
        sid = ident("source", row)
        if any(x[0]["source_id"] == sid for x in grouped_sources[key]):
            continue
        status, url, basis = rights(row["copyright"])
        exported = dict(source_id=sid, item_id=key, source_url=row["scan"], facsimile_url=row["scan"], shelfmark=row["shelf_mark"],
                        volume=row["volume"], source_image_filename=row["title_page_img"], image_rights_statement=row["copyright"],
                        image_rights_url=url, image_redistribution_status=status, rights_basis=basis,
                        rights_checked_date=snapshot["snapshot_date"], notes=row["note"])
        exclusion = source_evidence.get("source_image_exclusions", {}).get(row["title_page_img"])
        if exclusion:
            exported["notes"] = (exported["notes"] + " " if exported["notes"] else "") + "Local image excluded: " + exclusion
        reviewed = comparison["items"][key]
        if key in comparison.get("image_reassignments", {}) or reviewed["status"] == "conflicting":
            exported["notes"] += " Source comparison qualification: " + reviewed["notes"] + " Original metadata association retained for provenance; not accepted as verified title-page evidence."
        grouped_sources[key].append((exported, row["image_available"] and not exclusion))
        tables["title_page_sources"].append(exported)

    # Additive, copy-specific curation never overwrites the frozen snapshot.
    for key, decision in source_evidence["items"].items():
        if "source_url" not in decision:
            continue
        sid = decision.get("source_id", ident("source", key, decision["source_url"]))
        existing = next((row for row in tables["title_page_sources"] if row["source_id"] == sid), None)
        if existing is None:
            existing = dict.fromkeys(TABLES["title_page_sources"], "")
            existing.update(source_id=sid, item_id=key, image_redistribution_status="unclear")
            tables["title_page_sources"].append(existing)
            grouped_sources[key].append((existing, False))
        for field in TABLES["title_page_sources"]:
            if field in decision:
                existing[field] = decision[field]
        existing["notes"] = decision["notes"]
        if "rights_basis" in decision:
            existing["rights_checked_date"] = source_evidence["review_date"]
            existing["notes"] += " Rights record: " + decision["rights_metadata_url"]

    segment_audit = []
    unavailable_text = set()

    for key in sorted(snapshot["items"]):
        decision = source_evidence["items"].get(key, {})
        review = comparison["items"][key]
        choices = sorted(grouped_sources[key], key=lambda pair: (
            not (pair[1] and pair[0]["image_redistribution_status"] == "permitted"), not pair[1], not bool(pair[0]["source_url"]), pair[0]["source_id"]))
        chosen, available = choices[0] if choices else ({}, False)
        if "source_url" in decision:
            sid = decision.get("source_id", ident("source", key, decision["source_url"]))
            chosen = next(row for row in tables["title_page_sources"] if row["source_id"] == sid)
            available = bool(decision.get("image_path"))
        # A visually matching filename does not transfer permissions or establish
        # the physical copy represented by a catalogue access URL.
        inspected = review.get("image_filename", "")
        if inspected:
            exact = next((pair for pair in grouped_sources[key]
                          if pair[0]["source_image_filename"] == inspected), None)
            if exact:
                chosen, available = exact
            else:
                available = False
        if key in comparison.get("image_reassignments", {}):
            available = False
        if review["status"] in {"conflicting", "absent"}:
            available = False
        tp = {field: "" for field in TABLES["title_pages"]}
        tp.update(item_id=key, title_page_status="unverified", image_examined="unknown", has_illustration="unknown", transcription_method="unknown",
                  transcription_rights_statement="unknown", image_redistribution_status="unclear")
        tp["source_comparison_status"] = review["status"]
        for field in ["shelfmark", "source_url", "facsimile_url", "image_rights_statement", "image_rights_url", "image_redistribution_status", "rights_basis", "rights_checked_date"]:
            if field in chosen:
                tp[field] = chosen[field]
        if chosen:
            tp["notes"] = "Selected image/access source: " + chosen["source_id"] + ". Item-level transcription has not been linked to a specific source copy."
            if "Local image excluded:" in chosen.get("notes", ""):
                tp["notes"] += " " + chosen["notes"]
        if decision.get("image_path"):
            relative = Path(decision["image_path"])
            if not (ROOT / relative).is_file():
                raise FileNotFoundError("Curated source image missing: " + str(relative))
            if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != decision["image_sha256"]:
                raise ValueError("Curated source image differs from the inspected file: " + key)
            tp["image_path"] = relative.as_posix()
            counts["images"] += 1
        elif available and chosen["image_redistribution_status"] == "permitted":
            filename = Path(chosen["source_image_filename"]).name
            relative = Path("sources/images") / (key + Path(filename).suffix.lower())
            destination = ROOT / relative
            if args.media_dir:
                original = args.media_dir / filename
                if not original.is_file():
                    raise FileNotFoundError(original)
                shutil.copyfile(original, destination)
            elif not destination.is_file():
                raise FileNotFoundError("Permitted media not bundled; supply --media-dir for initial import: " + filename)
            tp["image_path"] = relative.as_posix()
            counts["images"] += 1
        text = snapshot["transcriptions"].get(key, {})
        transcription = "\n\n".join(text[c] for c in ["title", "imprint"] if text.get(c, "").strip())
        has_title = bool(text.get("title", "").strip())
        if "transcription" in decision:
            transcription = decision["transcription"]
            has_title = True
            tp["transcription_source"] = "scripts/inputs/source_evidence.json#/items/" + key
            tp["transcription_rights_statement"] = "New visual transcription of public-domain printed text; research contribution licensed CC BY 4.0."
            tp["image_examined"] = "yes"
        for field in ["title_page_status", "holding_institution", "has_illustration", "transcription_method"]:
            if field in decision:
                tp[field] = decision[field]
        if decision:
            tp["notes"] = ("Selected image/access source: " + chosen["source_id"] + ". " if chosen else "") + decision["notes"]
        if decision.get("title_page_status") == "absent":
            has_title = False
            transcription = ""
            tp["image_path"] = ""
        if "transcription" in review:
            transcription = review["transcription"]
            has_title = bool(transcription.strip())
            tp["transcription_source"] = "scripts/inputs/source_comparison.json#/items/" + key
            tp["transcription_method"] = "Imported transcription with documented source-based corrections; not a complete diplomatic proofread."
        if review["status"] in {"matched", "corrected", "conflicting"} and (inspected or decision.get("transcription")):
            tp["image_examined"] = "yes"
        if review["status"] in {"matched", "corrected"} and has_title:
            tp["title_page_status"] = decision.get("title_page_status", "printed")
        if review["status"] in {"conflicting", "missing_transcription", "absent"}:
            transcription = ""
            has_title = False
            tp["image_path"] = ""
        tp["notes"] += " Source comparison: " + review["notes"] + " Review record: scripts/inputs/source_comparison.json#/items/" + key + "."
        if inspected:
            tp["notes"] += " Inspected local image: " + inspected + "; SHA-256 " + review["image_sha256"] + "."
        if key in comparison.get("image_reassignments", {}):
            tp["notes"] += " Corrected local image association; physical-copy origin and copy-specific redistribution permission are not established by this reassignment."
        if has_title:
            path = Path("sources/transcriptions") / (key + ".txt")
            (ROOT / path).write_text(transcription + "\n", encoding="utf-8")
            tp["transcription_path"] = path.as_posix()
            if not tp["transcription_source"]:
                tp["transcription_source"] = ref("transcriptions", key)
            counts["transcriptions"] += 1
        tables["title_pages"].append(tp)
        if not has_title:
            unavailable_text.add(key)
            tp["notes"] = (tp["notes"] + " " if tp["notes"] else "") + "No usable title transcription supplied; title-page segmentation and semantic classifications are unassessed."
        for feature, value in snapshot["features"].get(key, {}).items():
            if not value.strip():
                continue
            for phrase in dict.fromkeys(p.strip() for p in value.split(" | ") if p.strip()):
                span, status = locate(transcription, phrase) if has_title else (None, "no_title_text")
                segment_audit.append(dict(item_id=key, feature=feature, phrase=phrase, alignment=status))
                if span is None:
                    continue
                start, end = span
                literal = transcription[start:end]
                tables["segments"].append(dict(segment_id=ident("segment", key, feature, start, end), item_id=key,
                                               segment_order="", category_id=FEATURE_MAP[feature], text=literal,
                                               start_offset=start, end_offset=end, review_status="retained_unverified",
                                               source_reference=ref("features", key), notes="Literal span aligned to the distributed transcription; category assignment remains an unverified retained interpretation."))
    (ROOT / "scripts/inputs/segmentation_audit.json").write_text(json.dumps({
        "method": "Split retained feature values at literal ' | ' separators; align uniquely after case, whitespace, compatibility-character and line-wrap hyphen normalization. Export the original transcription substring with exact offsets. Ambiguous and unmatched extractions are not exported as segments. No reading order or semantic review is inferred.",
        "phrases": segment_audit}, ensure_ascii=False, indent=2) + "\n")
    # An unavailable title is unassessed, rather than a negative observation.
    tables["annotations"] = [row for row in tables["annotations"] if row["item_id"] not in unavailable_text or row["category_id"].startswith("in_") or row["category_id"] == "elements_inclusion_basis"]
    tables["persons"] = sorted(persons.values(), key=lambda r: r["person_id"])
    tables["places"] = sorted(places.values(), key=lambda r: r["place_id"])
    segment_index = defaultdict(list)
    for row in tables["segments"]:
        segment_index[(row["item_id"], row["category_id"])].append(row)
    evidence = set()
    checked = 0
    item_disagreements = []
    for row in tables["annotations"]:
        cid, key = row["category_id"], row["item_id"]
        if cid not in recovered["rules"] or key not in representative_features:
            continue
        rule = recovered["rules"][cid]
        historical = evaluate(rule, representative_features[key])
        if historical != (row["value"] == "yes"):
            raise ValueError("Recovered rule differs from retained decision: " + key + "/" + cid)
        checked += 1
        own = snapshot["features"][key]
        if evaluate(rule, own) != historical:
            row["notes"] = "Historical rule used representative-level evidence that differs from this item's own extracted feature values; the item-level replay disagrees."
        if row["value"] == "yes":
            for field in evidence_fields(rule, own):
                for segment in segment_index[(key, FEATURE_MAP[field])]:
                    if evaluate(rule, {field: segment["text"]}):
                        evidence.add((row["annotation_id"], segment["segment_id"]))
    # The legacy union inherits only demonstrated lexical-trigger links from
    # its two component predicates, never a generic institutional segment.
    for key in snapshot["ecology"]:
        components = {ident("ann", key, cid) for cid in ["inst_jesuit", "jesuit_religious"]}
        evidence.update((ident("ann", key, "jesuit_marked"), segment) for annotation_id, segment in list(evidence) if annotation_id in components)
    tables["annotation_evidence"] = [dict(annotation_id=a, segment_id=s) for a, s in sorted(evidence)]
    full_checked = 0
    for key, fields in representative_features.items():
        for cid, rule in recovered["rules"].items():
            if cid in snapshot["ecology"].get(key, {}):
                if evaluate(rule, fields) != (snapshot["ecology"][key][cid] == "True"):
                    raise ValueError("Historical source replay differs: " + key + "/" + cid)
                if evaluate(rule, snapshot["features"][key]) != evaluate(rule, fields):
                    item_disagreements.append({"item_id": key, "category_id": cid,
                                               "retained_value": "yes" if evaluate(rule, fields) else "no",
                                               "own_item_value": "yes" if evaluate(rule, snapshot["features"][key]) else "no"})
                full_checked += 1
    audit = {"historical_predicates_checked": full_checked, "published_predicates_checked": checked, "historical_predicate_mismatches": 0,
             "own_item_disagreements": item_disagreements, "evidence_links": len(evidence),
             "evidence_meaning": "Recovered-rule lexical triggers in uniquely aligned literal transcription spans, with the original field restriction preserved; not a documented human semantic review or proof of source-copy identity."}
    (ROOT / recovered_path / "replay_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    used_media = {row[field] for row in tables["title_pages"] for field in ["image_path", "transcription_path"] if row[field]}
    for asset in previous_assets:
        relative = asset["path"]
        if relative.startswith(("sources/images/", "sources/transcriptions/")) and relative not in used_media:
            path = (ROOT / relative).resolve()
            if path.is_relative_to(ROOT / "sources") and path.is_file():
                path.unlink()
    for name, fields in TABLES.items():
        rows = sorted(tables[name], key=lambda r: tuple(str(r.get(k, "")) for k in PRIMARY[name]))
        with (ROOT / "data" / (name + ".csv")).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        counts[name] = len(rows)
    assets = []
    for folder in ["sources/images", "sources/transcriptions", "scripts/inputs", "LICENSES"]:
        for path in sorted((ROOT / folder).rglob("*")):
            if path.is_file():
                assets.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "hash": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()})
    package = {
        "profile": "tabular-data-package", "name": "framing-communities-of-learning-title-pages",
        "title": "Framing Communities of Learning: Title Pages of Euclid’s Elements and Early Modern Mathematical Education — Companion Dataset",
        "version": "0.5.0", "description": "Layered companion research dataset restricted to 1482–1705, with documented author curation and separately identified primary-evidence imports.",
        "licenses": [{"name": "CC-BY-4.0", "path": "LICENSES/CC-BY-4.0.txt", "title": "Creative Commons Attribution 4.0 International"}],
        "x-code-license": {"name": "MIT", "path": "LICENSES/MIT.txt"},
        "x-rights-scope": "CC BY 4.0 covers the research team's data, documentation and classifications; MIT covers code. Third-party media and source material retain their separately recorded rights.",
        "x-status": "incomplete", "x-snapshot-date": snapshot["snapshot_date"],
        "x-provenance": "scripts/inputs/provenance.json", "x-assets": assets,
        "x-recovered-provenance": recovered_path + "provenance.json",
        "resources": [],
    }
    for name, fields in TABLES.items():
        path = ROOT / "data" / (name + ".csv")
        schema_fields = []
        for field in fields:
            numeric = field in {"year_start", "year_end", "segment_order", "start_offset", "end_offset"}
            spec = {"name": field, "type": "integer" if numeric else "date" if field == "rights_checked_date" else "string", "description": FIELD_NOTES[field]}
            constraints = {}
            if field in PRIMARY[name]:
                constraints["required"] = True
            if field in ENUMS:
                constraints["enum"] = ENUMS[field]
            if constraints:
                spec["constraints"] = constraints
            schema_fields.append(spec)
        package["resources"].append({"name": name, "path": "data/" + name + ".csv", "profile": "tabular-data-resource", "format": "csv", "encoding": "utf-8",
                                      "description": DESCRIPTIONS[name], "bytes": path.stat().st_size,
                                      "hash": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
                                      "x-row-count": counts[name], "x-status": "incomplete",
                                      "schema": {"fields": schema_fields, "missingValues": [""], "primaryKey": PRIMARY[name], "foreignKeys": FOREIGN[name]}})
    (ROOT / "datapackage.json").write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n")
    codebook = ["# Codebook", "", "Status: incomplete development version 0.5.0.", "",
                "## Layers and keys", "",
                "Historical evidence comprises bibliographic metadata in `items.csv`, source-copy records and media/transcriptions. Researcher interpretation comprises segments, annotations, entity identifications, relationships and historical regions. `bibliographic_category` is an interpretation stored with the item metadata for convenience.", "",
                "`item_id` identifies the neutral research unit throughout. Each item has one title-page record. Multiple source copies are recorded in `title_page_sources.csv`; they are witnesses/access sources, not additional items. Person and place identifiers represent literal frozen metadata labels, not completed authority disambiguation.", "",
                "## Missing values and evidence", "",
                "Empty CSV cells are missing. Explicit yes/no/unknown decisions are distinct from a missing annotation. Retained false markers describe the retained classification, not demonstrated historical absence. `retained_unverified` does not claim a new human review. `unreviewed` marks imported person relationships awaiting disambiguation. Annotation evidence links now identify reproducible lexical triggers under the recovered historical rule, in the item's own extracted segments. They are computational evidence, not a new semantic reading. No cross-item or merely nearby segment is used as evidence.", "",
                "## Recovered historical rules", "",
                "The June chat 'Reassess title page trends' preserves the exact Python predicates for the 11 exported claim markers, 26 granular social markers, and the earlier broad religious marker. Their replay reproduces all 30,856 retained representative-level decisions checked. Some historical feature values were aggregated at representative/reprint-group level and differ from the own-item segments; disagreements are identified in annotation notes and scripts/inputs/recovered/replay_audit.json. Retained decisions are not silently replaced by own-item replays.", "",
                "The recovered eight-way assignments reproduce the 78-item historical heuristic. It searched metadata and subject labels as well as title-page text, with later keyword matches overriding earlier ones. Its original note explicitly calls the scheme provisional. Narrow categories such as brevity, philological restoration, symbolic/algebraic method and institutional audience remain distinct; the broad recovered markers do not automatically populate them. Operational rules can be much broader than their interpretive labels: canonical identity includes generic geometry/principles terms; translation includes language names; named_private_patron means any dedication; the legacy Jesuit union can match non-Jesuit religious wording.", "",
                "## Transcriptions and segments", "",
                "Imported transcription files concatenate title and imprint with a blank line and final newline. New visual transcriptions and copy-specific decisions are recorded in scripts/inputs/source_evidence.json. Printed engraved title pages qualify even if a local filename says frontispiece; separate frontispieces and colophons are excluded. Long s and letter spacing are normalized only where the recorded method says so. Manuscript additions are excluded, except that the author has explicitly accepted the handwritten title of bib-174 as a substitute; its text remains unavailable pending verification. s.l_1650 has no title page; Venice_1482 has an opening heading rather than a separate title page. Both remain bibliographic records and are excluded from title-page analysis. All other unverified cases remain explicit; a missing transcription does not mean no title page existed.", "",
                "All 845 items have an explicit source-comparison outcome in `title_pages.csv`, with methods, inspected image hashes, qualifications and additive corrections in `scripts/inputs/source_comparison.json`. Matched means visual title/work and available-imprint agreement, not exhaustive diplomatic proofreading or proof of the original physical copy. Corrected marks documented changes to imported text. Conflicting records and placeholder/missing texts receive no distributed transcription, segments or title-page semantic classifications; their original imports remain in the frozen input snapshot. No-local-image texts remain available as explicitly unverified imports. The systematic numbered-image filename mismatch is documented without transferring another witness’s permissions. A general title or a specified volume title is analysed as one leaf; unseen additional volume titles are not combined with it.", "",
                "A segment is a literal span of the distributed transcription, carrying an imported category assignment. Joined historical extractions are split at ` | `, then aligned conservatively after normalization of case, whitespace, compatibility ligatures/long s and line-wrap hyphenation. The original source substring and exact Unicode code-point offsets are exported. Ambiguous or unmatched extractions are omitted from segments and recorded in scripts/inputs/segmentation_audit.json; original values remain in the input snapshot. No reading order is inferred from feature columns. This verifies textual location, not semantic categorization or source-copy identity. Items without title text receive no title-page semantic annotations. The 26 Appendix A categories and three additional extraction categories are defined separately from their observed assignments. Empty categories do not imply assessed absence.", "",
                "## Reproduction and counting", "",
                "The package is restricted to dated items within 1482–1705. Its 845 records start from 812 comparison representatives and 292 items in the period-restricted frozen geography source population. Author corrections yield 260 Elements and 552 other comparison representatives and 291 Elements-geography items. The Rotterdam Stevin item 1QQS64 is excluded from Elements geography but retained as a related-item witness for RH6KEE. Elements-only memberships follow documented item categorizations; frozen source memberships remain distinguishable in the input snapshot. The former unrestricted population and its 25 extra items are excluded. There is no complete preserved raw-to-matrix reconstruction. The bundled selected-input snapshot is the explicit reproduction boundary for this export.", "",
                "Date filtering and quarter-century assignment use year_start. By author instruction, London_1680–81 is dated to 1680, Mainz_1611_1612 to 1611, and bib-248 to 1491; year_end equals year_start for these items, and their source dates are preserved in notes. Language capitalization is normalized and comma-separated languages are counted individually; multilingual items can contribute to several denominators. Firenze is normalized to Florence and Louvain to Leuven, with original labels preserved in item_places.place_as_recorded. Profiles group the complete literal author/editor string; they are not automatically individual-person counts or established textual lineages.", "",
                "`reprint_of` imports the explicit related-item field from elements-dh's selected-studies metadata export. Where that field has no entry, an explicit two-member reprint cluster with both members included supplies an unambiguous related-item link; its cluster ID is recorded in notes. Larger or conflicting clusters do not generate arbitrary targets. Reciprocal and forward-date links record related items, not a demonstrated chronological genealogy. Only in-package targets are foreign-keyed; references to outside targets are preserved in item notes and the source snapshot. Representative mapping remains a separate analytical mapping. Classifications are exported only for their own representative items; no semantic flags are silently propagated to other title pages.", "",
                "The reason included in 'Euclid in print' catalog is assigned from explicit origin_eip_csv membership in the imported corpus metadata. Absence of that provenance tag does not establish that an item is absent from the catalogue. Other inclusion rationales remain unassigned until documented. See the catalogue reference in README.md.", "",
                "## Image rights", "",
                "Rights are interpreted per source-copy row. Public-domain/no-copyright declarations and explicit CC BY 4.0 statements can qualify a matching local image for inclusion. Restrictive, qualified, unknown or absent statements are not automatically cleared. The selected permitted image is copied byte-for-byte in its original format. Other copies retain their source links and statements even when no image is distributed. Explicit new examinations and rights checks are recorded in source_evidence.json. The reproducible OCR coverage screen in source_screen.json is a triage aid, not visual verification or proof of source-copy alignment. Known wrong-work images and dedication leaves are excluded from title-page use with the reason retained on their source rows.", "",
                "## Tables and columns", ""]
    for name, fields in TABLES.items():
        codebook.extend(["### " + name + ".csv", "", DESCRIPTIONS[name], "", "Primary key: " + ", ".join("`" + k + "`" for k in PRIMARY[name]) + ".", "", "| Column | Definition |", "|---|---|"])
        for field in fields:
            codebook.append("| `" + field + "` | " + FIELD_NOTES[field].replace("|", "\\|") + " |")
        codebook.append("")
    (ROOT / "CODEBOOK.md").write_text("\n".join(codebook) + "\n")
    print(json.dumps(dict(counts), sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, help="Original image store, used only for initial byte-for-byte permitted-image import.")
    build(parser.parse_args())
