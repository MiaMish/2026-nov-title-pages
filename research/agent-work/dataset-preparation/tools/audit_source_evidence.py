#!/usr/bin/env python3
"""Maintainer audit: compare item transcriptions to local source-copy images.

OCR is a screening aid, never a replacement for source reading or proof of the
exact physical copy originally transcribed. OCR text stays in the supplied cache.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import unicodedata

ROOT = Path(__file__).resolve().parents[4] / 'dataset'


def words(text):
    text = unicodedata.normalize("NFKD", text.replace("æ", "ae").replace("Æ", "AE").replace("œ", "oe").replace("ſ", "s"))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower().replace("v", "u").replace("j", "i")
    text = re.sub(r"(?<=\w)[-¬]\s*\n\s*(?=\w)", "", text)
    return [w for w in re.findall(r"[^\W_]+", text, re.UNICODE) if len(w) >= 3]


def coverage(reference, observed):
    ref = Counter(words(reference)); got = Counter(words(observed))
    if not ref:
        return 0.0
    return round(sum(min(n, got[w]) for w, n in ref.items()) / sum(ref.values()), 4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image-dir", type=Path, required=True)
    parser.add_argument("--ocr-cache", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.ocr_cache.mkdir(parents=True, exist_ok=True)
    snapshot = json.loads((ROOT / "scripts/inputs/research_inputs.json").read_text())
    items = {r["item_id"]: r for r in csv.DictReader((ROOT / "data/items.csv").open())}
    copies = list(csv.DictReader((ROOT / "data/title_page_sources.csv").open()))
    available = {}
    for row in copies:
        name = Path(row["source_image_filename"]).name
        if name and (args.image_dir / name).is_file():
            available.setdefault(name, row["item_id"])
    # Unlinked local image candidates are recorded as such, never assigned an
    # institution, rights statement or source-copy link by filename alone.
    for path in args.image_dir.iterdir():
        for suffix in ["_tp", "_frontispiece"]:
            if suffix in path.name.lower():
                prefix = path.name[:path.name.lower().index(suffix)].lower()
                key = next((key for key in items if key.lower() == prefix), None)
                if key:
                    available.setdefault(path.name, key)
                break
    languages = {"Latin": "lat", "French": "fra", "English": "eng", "Dutch": "nld", "German": "deu+frk", "Italian": "ita_old", "Spanish": "spa_old", "Portuguese": "por", "Greek": "grc", "Chinese": "chi_tra", "Arabic": "ara"}

    def ocr(entry):
        name, key = entry
        path = args.image_dir / name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        cache = args.ocr_cache / (digest + ".json")
        if cache.exists():
            return name, json.loads(cache.read_text())
        requested = [languages.get(v.strip(), "eng") for v in items[key]["languages"].split(",")]
        language = "+".join(dict.fromkeys(v for part in requested for v in part.split("+")))
        result = subprocess.run(["tesseract", str(path), "stdout", "-l", language, "--psm", "11"], capture_output=True, text=True, timeout=90, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
        data = {"sha256": digest, "engine": "tesseract", "languages": language, "psm": 11, "text": result.stdout, "returncode": result.returncode}
        cache.write_text(json.dumps(data, ensure_ascii=False))
        return name, data

    recognized = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(ocr, pair): pair for pair in available.items()}
        for number, future in enumerate(as_completed(futures), 1):
            try:
                name, data = future.result(); recognized[name] = data
            except Exception as error:
                name = futures[future][0]; recognized[name] = {"error": type(error).__name__, "text": ""}
            if number % 100 == 0:
                print(f"OCR screened {number}/{len(futures)} local images", flush=True)
    results = {}
    for key in items:
        title = snapshot["transcriptions"].get(key, {})
        text = "\n\n".join(title.get(f, "") for f in ["title", "imprint"] if title.get(f, "").strip())
        candidates = []
        for name, item in available.items():
            if item != key:
                continue
            data = recognized[name]
            candidates.append({"image_filename": name, "sha256": data.get("sha256", ""), "transcription_word_coverage": coverage(text, data["text"]),
                               "source_ids": [r["source_id"] for r in copies if r["item_id"] == key and Path(r["source_image_filename"]).name == name],
                               "ocr_error": data.get("error", "")})
        candidates.sort(key=lambda c: (-c["transcription_word_coverage"], c["image_filename"]))
        results[key] = {"has_title_transcription": bool(title.get("title", "").strip()), "candidates": candidates,
                        "status": "ocr_screened" if candidates else "text_only" if text else "unavailable"}
    output = {"method": "Tesseract word-coverage screen; not a visual or diplomatic review", "items": results, "image_count": len(recognized)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"items": len(results), "images_screened": len(recognized), "status_counts": Counter(r["status"] for r in results.values())}))


if __name__ == "__main__":
    main()
