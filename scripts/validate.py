#!/usr/bin/env python3
"""Validate the Moon tool catalogue files.

Checks:
  1. JSON parses and its "total" matches the number of entries.
  2. Every entry has non-empty bucket, category, name, url and description.
  3. Every url is http/https and unique.
  4. CSV row count equals the JSON entry count, and name/url pairs match.

Exits 0 on success, 1 on the first failure class found (with a summary).
"""

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "offensive-security-tools.json"
CSV_PATH = ROOT / "offensive-security-tools.csv"

REQUIRED = ("bucket", "category", "name", "url", "description")


def load_json():
    with JSON_PATH.open(encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or "tools" not in data:
        raise ValueError("top-level JSON must be an object with a 'tools' array")
    return data


def check_entries(tools):
    errors = []
    seen = {}
    for idx, tool in enumerate(tools):
        where = f"tools[{idx}]"
        if not isinstance(tool, dict):
            errors.append(f"{where}: not an object")
            continue
        for field in REQUIRED:
            if not str(tool.get(field, "")).strip():
                errors.append(f"{where}: missing required field '{field}'")
        url = str(tool.get("url", ""))
        if not url.startswith(("https://", "http://")):
            errors.append(f"{where}: url is not http(s): {url!r}")
        if url in seen:
            errors.append(f"{where}: duplicate url {url} (also tools[{seen[url]}])")
        else:
            seen[url] = idx
    return errors


def check_csv(tools):
    errors = []
    with CSV_PATH.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != len(tools):
        errors.append(f"CSV has {len(rows)} rows, JSON has {len(tools)} entries")
    json_pairs = {(t["name"], t["url"]) for t in tools}
    csv_pairs = {(r.get("name", ""), r.get("url", "")) for r in rows}
    if json_pairs != csv_pairs:
        only_json = sorted(json_pairs - csv_pairs)[:5]
        only_csv = sorted(csv_pairs - json_pairs)[:5]
        if only_json:
            errors.append(f"CSV missing {len(json_pairs - csv_pairs)} JSON entries, e.g. {only_json}")
        if only_csv:
            errors.append(f"JSON missing {len(csv_pairs - json_pairs)} CSV rows, e.g. {only_csv}")
    return errors


def main():
    try:
        data = load_json()
    except Exception as exc:  # noqa: BLE001 - report any parse problem as a failure
        print(f"FAIL: cannot read {JSON_PATH.name}: {exc}")
        return 1

    tools = data["tools"]
    errors = []
    if data.get("total") != len(tools):
        errors.append(f"'total' is {data.get('total')!r} but {len(tools)} entries present")
    errors.extend(check_entries(tools))
    errors.extend(check_csv(tools))

    if errors:
        print(f"FAIL: {len(errors)} problem(s) found")
        for err in errors[:50]:
            print(f"  - {err}")
        if len(errors) > 50:
            print(f"  ... and {len(errors) - 50} more")
        return 1

    buckets = {}
    for tool in tools:
        buckets[tool["bucket"]] = buckets.get(tool["bucket"], 0) + 1
    print(f"OK: {len(tools)} entries validated")
    print(f"  buckets: {buckets}")
    print(f"  unique urls: {len({t['url'] for t in tools})}")
    return 0


if __name__ == "__main__":
    sys.exit(main())