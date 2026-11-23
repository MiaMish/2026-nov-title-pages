#!/usr/bin/env python3
"""Maintainer utility: recover research rules and assignments without executing old commands."""
import argparse
import ast
import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4] / 'dataset'
THREAD = "019eb0d8-63e4-7390-8d53-3d91cd85e30e"
OLD_BASE = "tps_title_page_extraction_review/analysis_companion/"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def literals(command):
    code = command.split("\n", 1)[1].rsplit("\nPY", 1)[0]
    found = {}
    for node in ast.parse(code).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                found[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, TypeError):
                pass
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-repository", type=Path, required=True)
    parser.add_argument("--bibliography", type=Path, required=True, help="External manuscript references.bib")
    parser.add_argument("--rollout", type=Path, required=True)
    args = parser.parse_args()
    target = ROOT / "scripts/inputs/recovered"
    target.mkdir(exist_ok=True)
    snapshot = json.loads((ROOT / "scripts/inputs/research_inputs.json").read_text())
    decoded = subprocess.run(["zstd", "-dc", str(args.rollout)], capture_output=True, check=True).stdout
    commands = {}
    for line_number, line in enumerate(decoded.decode().splitlines(), 1):
        obj = json.loads(line)
        payload = obj.get("payload", {})
        arguments = payload.get("arguments")
        if not isinstance(arguments, str):
            continue
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            continue
        command = arguments.get("cmd", "")
        for name, token in [("claims", "claim_patterns = {"), ("social", "audience_patterns={"), ("coarse_social", "social_patterns={"), ("intellectual", "value_patterns={"), ("eight_way", "routes.append(route)")]:
            if token in command and "python3 - <<'PY'" in command:
                commands.setdefault(name, {"command": command, "line": line_number, "timestamp": obj.get("timestamp")})
    required = {"claims", "social", "coarse_social", "intellectual", "eight_way"}
    if not required <= commands.keys():
        raise ValueError("Required historical commands not found")
    constants = {name: literals(info["command"]) for name, info in commands.items()}
    rules = {}
    for name, patterns in constants["claims"]["claim_patterns"].items():
        cid = "claim_" + name
        if cid in next(iter(snapshot["ecology"].values())):
            rules[cid] = {"fields": constants["claims"]["FIELDS"], "patterns": patterns, "normalization": "lower_whitespace", "source_command": "claims"}
    social = constants["social"]
    for prefix, name, field in [("aud", "audience_patterns", "audience"), ("inst", "institution_patterns", "institutions"), ("role", "editor_patterns", "editor_description"), ("pat", "patron_patterns", "dedicatee_name")]:
        for suffix, pattern in social[name].items():
            cid = prefix + "_" + suffix
            rules[cid] = {"fields": [field], "patterns": [pattern], "normalization": "ascii_words", "source_command": "social", "nonempty": cid == "pat_named_private_patron"}
    rules["jesuit_religious"] = {
        "fields": ["audience", "institutions", "editor_description", "dedicatee_name"],
        "patterns": [constants["coarse_social"]["social_patterns"]["jesuit_religious"]],
        "normalization": "ascii_words", "source_command": "coarse_social",
    }
    output = {"rules": rules, "historical_intellectual_patterns": constants["intellectual"]["value_patterns"],
              "normalization": {"lower_whitespace": "Join nonempty source fields with ' | '; lowercase; collapse whitespace; strip outer whitespace; regex search with IGNORECASE.",
                                "ascii_words": "Join nonempty source fields with ' | '; Unicode NFKD; ASCII encode ignoring non-ASCII; lowercase; replace each run outside a-z0-9 with one space; regex search. named_private_patron instead tests nonempty normalized text."},
              "commands": {name: {"line": info["line"], "timestamp": info["timestamp"], "sha256": sha(info["command"].encode()), "source_excerpt": info["command"]} for name, info in commands.items()}}
    (target / "rules.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    commit = subprocess.run(["git", "-C", str(args.source_repository), "rev-parse", "85e2936a6^"], capture_output=True, text=True, check=True).stdout.strip()
    git_sources = []

    def git_file(relative):
        path = OLD_BASE + relative
        data = subprocess.run(["git", "-C", str(args.source_repository), "show", commit + ":" + path], capture_output=True, check=True).stdout
        git_sources.append({"path": path, "sha256": sha(data)})
        return data

    raw = git_file("exploration/old_presentation_audit/non_elements_euclid_or_elements_cases_classified.csv")
    old = list(csv.DictReader(io.StringIO(raw.decode())))
    categories = {r["classification_key"]: {"value": r["euclid_outside_elements_route"], "basis": "recovered historical heuristic; not a documented human review"} for r in old if r["classification_key"] in snapshot["items"]}
    if len(categories) != 78:
        raise ValueError("Recovered case population differs from the expected 78")
    (target / "euclid_reference_types.json").write_text(json.dumps(categories, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    # Preserve the small original case table because the historical heuristic
    # searched metadata/classification columns as well as title-page text.
    (target / "euclid_reference_cases.csv").write_bytes(raw)
    profile = git_file("exploration/old_presentation_audit/NON_ELEMENTS_EUCLID_ELEMENTS_PROFILE.md").decode()
    terms = git_file("orientation/ANALYSIS_TERMS.md").decode()
    (target / "historical_context.json").write_text(json.dumps({"eight_way_profile": profile, "analysis_terms": terms}, ensure_ascii=False, indent=2) + "\n")
    bibliography_path = args.bibliography.resolve()
    bibliography = bibliography_path.read_text()
    lines = bibliography.splitlines()
    mappings = {}
    for index, line in enumerate(lines):
        match = re.match(r"@\w+\{([^,]+),", line)
        if not match:
            continue
        prefix = []
        cursor = index - 1
        while cursor >= 0 and (not lines[cursor].strip() or lines[cursor].lstrip().startswith("%")):
            prefix.append(lines[cursor])
            cursor -= 1
        comments = "\n".join(reversed(prefix))
        keyed = re.search(r"Frozen metadata:.*?\bkey ([^\s]+)", comments)
        bare = re.search(r"Frozen metadata: ([^\s]+)", comments)
        candidate = keyed[1].rstrip(".") if keyed else bare[1].rstrip(".") if bare else ""
        if candidate in snapshot["items"]:
            mappings[match[1]] = candidate
    groups = {
        "clavius_lineage_citations": ["clavius1574", "clavius1589", "clavius1603", "clavius1629", "clavius-and-grienberger1629", "clavius-and-grienberger1655", "clavius1591", "magnien-and-gracile1607", "magnien-and-gracile1627", "clavius1607", "clavius1654", "clavius-et-al1636", "van-schooten1662"],
        "clavius_jesuit_citations": ["clavius1574", "clavius1589", "clavius1591", "clavius1603", "clavius1607", "clavius1629", "clavius1654", "clavius-and-grienberger1629", "clavius-and-grienberger1655", "clavius-grienberger-and-durandus1636"],
        "commandino_citations": ["briggs1620", "leeke-and-serle1661", "fioravanti1679", "commandino-and-spacciuoli1575", "commandino1572", "commandino-and-spacciuoli1619a", "commandino-and-spacciuoli1619b"],
    }
    case_sets = {}
    for name, keys in groups.items():
        mapped = {key: mappings.get(key) for key in keys}
        members = sorted({value for value in mapped.values() if value})
        case_sets[name] = {"citations": mapped, "distinct_item_ids": members, "citation_count": len(keys),
                           "distinct_item_count": len(members), "basis": "Explicit item-key comments in the current bibliography; not a new verification of the quoted historical relationship."}
    (target / "named_reference_citations.json").write_text(json.dumps(case_sets, ensure_ascii=False, indent=2) + "\n")
    ecology = {row["classification_key"]: row for row in csv.DictReader((ROOT.parent / "research/data/analysis_ready/elements_ecology.csv").open())}
    fields = sorted({field for rule in rules.values() for field in rule["fields"]})
    # These are the historical representative-level feature values, not new
    # evidence assigned to an individual title-page witness.
    historical = {key: {field: ecology[key][field] for field in fields} for key in snapshot["ecology"]}
    (target / "representative_features.json").write_text(json.dumps(historical, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    provenance = {"thread_id": THREAD, "thread_title": "Reassess title page trends", "source_repository": "elements-dh", "git_commit": commit,
                  "rollout_sha256": sha(decoded), "git_sources": git_sources,
                  "representative_features_source": "Frozen research/data/analysis_ready/elements_ecology.csv, restricted to included representatives",
                  "representative_features_source_sha256": sha((ROOT.parent / "research/data/analysis_ready/elements_ecology.csv").read_bytes()),
                  "named_reference_citations_source": str(bibliography_path) + ", explicit frozen-metadata key comments",
                  "named_reference_citations_source_sha256": sha(bibliography_path.read_bytes()),
                  "recovery_date": "2026-11-21", "human_review_status": "No comprehensive human semantic-review record recovered."}
    (target / "provenance.json").write_text(json.dumps(provenance, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"rules": len(rules), "eight_way_assignments": len(categories), "representatives": len(historical), "source_commit": commit}))


if __name__ == "__main__":
    main()
