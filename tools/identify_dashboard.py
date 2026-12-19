#!/usr/bin/env python3
"""Identify dashboard files only by exact SHA-256 matches in a reference catalog.

Unknown hashes remain unknown. This tool never infers a build from a filename.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

HASH_RE = re.compile(r"^[0-9a-f]{64}$")
GENERATIONS = {"blades", "nxe", "17559"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_catalog(path: Path) -> list[dict]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read catalog: {exc}")
    if data.get("schemaVersion") != 1 or not isinstance(data.get("references"), list):
        raise SystemExit("Unsupported catalog: expected schemaVersion 1 and a references array.")

    seen: set[str] = set()
    for index, item in enumerate(data["references"]):
        if not isinstance(item, dict):
            raise SystemExit(f"Catalog entry {index} is not an object.")
        digest = item.get("sha256", "")
        if not isinstance(digest, str) or not HASH_RE.fullmatch(digest):
            raise SystemExit(f"Catalog entry {index} has an invalid SHA-256.")
        if digest in seen:
            raise SystemExit(f"Duplicate SHA-256 in catalog: {digest}")
        seen.add(digest)
        if item.get("generation") not in GENERATIONS:
            raise SystemExit(f"Catalog entry {index} has an unsupported generation.")
        if item.get("verified") is not True:
            raise SystemExit(f"Catalog entry {index} is not marked verified.")
        for field in ("dashboardVersion", "fileName", "source"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise SystemExit(f"Catalog entry {index} is missing {field}.")
    return data["references"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Dashboard file or directory")
    parser.add_argument(
        "--catalog",
        type=Path,
        default=Path("EXPDRIVE/360str2USB/config/dashboard-hash-catalog.json"),
        help="Verified hash catalog JSON",
    )
    args = parser.parse_args()

    if not args.path.exists():
        parser.error(f"path does not exist: {args.path}")
    catalog = load_catalog(args.catalog)
    targets = [args.path] if args.path.is_file() else sorted(
        p for p in args.path.rglob("*") if p.is_file()
    )

    results = []
    for target in targets:
        digest = sha256_file(target)
        matches = [entry for entry in catalog if entry["sha256"] == digest]
        if len(matches) == 1:
            identity = {
                "status": "exact-reference-match",
                "generation": matches[0]["generation"],
                "dashboardVersion": matches[0]["dashboardVersion"],
                "referenceFileName": matches[0]["fileName"],
                "referenceSource": matches[0]["source"],
            }
        elif len(matches) > 1:
            identity = {"status": "catalog-ambiguity", "matchCount": len(matches)}
        else:
            identity = {
                "status": "unknown",
                "reason": "No exact SHA-256 match in the verified reference catalog.",
            }
        results.append({
            "path": str(target),
            "sizeBytes": target.stat().st_size,
            "sha256": digest,
            "identity": identity,
        })

    print(json.dumps({
        "tool": "360str2USB dashboard build identifier",
        "mode": "read-only",
        "catalog": str(args.catalog),
        "catalogEntryCount": len(catalog),
        "results": results,
        "limitations": [
            "Only exact hashes in the manually verified catalog can identify a build.",
            "Unknown does not mean invalid; it means no trusted reference match exists.",
            "A hash match does not establish runtime compatibility or safety.",
            "No files are modified, installed, patched, renamed, or deleted.",
        ],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
