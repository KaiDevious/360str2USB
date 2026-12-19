#!/usr/bin/env python3
"""Create a read-only SHA-256 inventory of a 360str2USB dashboard library."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

GROUPS = ("blades", "nxe", "17559")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Path to 360str2USB/dashboards")
    args = parser.parse_args()
    root = args.root

    if not root.is_dir():
        parser.error(f"dashboard library directory not found: {root}")

    report = {
        "tool": "360str2USB dashboard library inventory",
        "mode": "read-only",
        "root": str(root),
        "groups": {},
        "warnings": [
            "Inventory and hashes do not establish authenticity or compatibility.",
            "No files are installed, patched, renamed, moved, or deleted.",
        ],
    }

    for group in GROUPS:
        folder = root / group
        entries = []
        if folder.is_dir():
            for path in sorted(p for p in folder.rglob("*") if p.is_file()):
                entries.append({
                    "relativePath": path.relative_to(root).as_posix(),
                    "sizeBytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                })
        report["groups"][group] = {
            "directoryPresent": folder.is_dir(),
            "fileCount": len(entries),
            "files": entries,
        }

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
