#!/usr/bin/env python3
"""Check that every manifest is one its game's boards can use.

A board refuses a manifest that names another game, so a file published to the
wrong folder would stop that game's updates without an error anyone sees.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCTS = ("carrycards", "carrydice", "carryboards")
RELEASES = "https://github.com/Kevhenry/carry-update/releases/download/"


def problems(product, doc):
    if not isinstance(doc, dict):
        return ["not a JSON object"]
    bad = []
    if doc.get("product") != product:
        bad.append(f"product is {doc.get('product')!r}, not {product!r}")
    if not isinstance(doc.get("hasUpdate"), bool):
        bad.append("hasUpdate is not true or false")
    if doc.get("hasUpdate") is not True:
        return bad
    if not isinstance(doc.get("version"), str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,32}", doc["version"]):
        bad.append("version is missing or has characters a board drops")
    if type(doc.get("build")) is not int or doc["build"] <= 0:
        bad.append("build is not a positive whole number")
    if not str(doc.get("url", "")).startswith(f"{RELEASES}{product}-"):
        bad.append(f"url is not one of this repository's {product} releases")
    if not re.fullmatch(r"[0-9a-f]{128}", str(doc.get("signature", ""))):
        bad.append("signature is not 128 lowercase hex digits")
    return bad


def main():
    failed = 0
    for product in PRODUCTS:
        for name in ("ota.json", "ota-dev.json"):
            path = ROOT / product / name
            try:
                found = problems(product, json.loads(path.read_text(encoding="utf-8")))
            except (OSError, ValueError) as exc:
                found = [str(exc)]
            for p in found:
                print(f"FAIL {product}/{name}: {p}")
            failed += bool(found)
    if failed:
        return 1
    print("OK - all six manifests are usable")
    return 0


if __name__ == "__main__":
    sys.exit(main())
