#!/usr/bin/env python3
"""Read-only Xbox 360 dashboard file inspector.

This tool identifies common file signatures and computes SHA-256 hashes.
It does not patch, convert, rename, extract, or write to inspected files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

SIGNATURES = {
    b"XEX2": "Xbox 360 XEX2 executable",
    b"CON ": "Xbox 360 CON package (STFS)",
    b"LIVE": "Xbox 360 LIVE package (STFS)",
    b"PIRS": "Xbox 360 PIRS package (STFS)",
}


def inspect_file(path: Path) -> dict[str, object]:
    digest = hashlib.sha256()
    first = b""
    size = 0
    with path.open("rb") as stream:
        first = stream.read(16)
        size = len(first)
        digest.update(first)
        while True:
            chunk = stream.read(1024 * 1024)
            if not chunk:
                break
            size += len(chunk)
            digest.update(chunk)

    signature = first[:4]
    detected = SIGNATURES.get(signature, "Unknown signature")
    suffix = path.suffix.lower()
    notes: list[str] = []

    if suffix == ".xex" and signature != b"XEX2":
        notes.append("File extension is .xex, but the XEX2 signature was not found at byte 0.")
    elif signature == b"XEX2" and suffix != ".xex":
        notes.append("XEX2 content has a non-.xex extension; extension alone does not determine format.")

    if signature in (b"CON ", b"LIVE", b"PIRS"):
        notes.append("STFS package detected; this is not a dashboard executable.")
    if signature == b"XEX2":
        notes.append("Executable identified only. Dashboard build and kernel compatibility require separate metadata and testing.")

    return {
        "path": str(path),
        "size_bytes": size,
        "sha256": digest.hexdigest(),
        "signature_hex": signature.hex(),
        "signature_ascii": signature.decode("ascii", errors="replace"),
        "detected_format": detected,
        "notes": notes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="File or directory to inspect")
    args = parser.parse_args()
    target = args.path

    if not target.exists():
        parser.error(f"path does not exist: {target}")

    files = [target] if target.is_file() else sorted(p for p in target.rglob("*") if p.is_file())
    report = {
        "tool": "360str2USB dashboard inspector",
        "mode": "read-only",
        "files": [inspect_file(p) for p in files],
        "limitations": [
            "A signature does not prove a file is genuine, complete, or safe.",
            "This tool does not identify the dashboard build from XEX contents.",
            "This tool does not convert or patch Blades, NXE, or 17559 files.",
            "Never replace console system files based only on this report.",
        ],
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
