#!/usr/bin/env python3
"""Read-only EXPDRIVE project storage browser.

This computer-side tool browses a supplied EXPDRIVE directory. It does not
connect to the Xbox 360, create folders, copy files, or modify the HDD.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

PROJECT_ROOT = Path("360str2USB")


def build_report(root: Path) -> dict:
    project = root / PROJECT_ROOT
    report = {
        "tool": "360str2USB storage manager",
        "mode": "read-only",
        "drivePath": str(root),
        "projectPath": str(project),
        "exists": project.is_dir(),
        "entries": [],
        "notes": [
            "This tool browses a supplied computer-side path only.",
            "It does not connect to the Xbox 360 or verify Hdd1:.",
            "No files are created, copied, renamed, moved, or deleted.",
        ],
    }
    if not project.is_dir():
        return report

    for item in sorted(project.rglob("*"), key=lambda p: str(p).lower()):
        # Do not follow symbolic links or report their targets.
        if item.is_symlink():
            report["entries"].append({
                "path": item.relative_to(root).as_posix(),
                "type": "symlink",
            })
            continue
        if item.is_dir():
            kind = "directory"
            size = None
        elif item.is_file():
            kind = "file"
            try:
                size = item.stat().st_size
            except OSError:
                size = None
        else:
            kind = "other"
            size = None
        report["entries"].append({
            "path": item.relative_to(root).as_posix(),
            "type": kind,
            "sizeBytes": size,
        })
    report["entryCount"] = len(report["entries"])
    report["fileCount"] = sum(e["type"] == "file" for e in report["entries"])
    report["directoryCount"] = sum(e["type"] == "directory" for e in report["entries"])
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expdrive", type=Path, help="mounted EXPDRIVE directory")
    parser.add_argument("--json", action="store_true", help="emit JSON (default)")
    args = parser.parse_args()
    root = args.expdrive.expanduser()
    report = build_report(root)
    print(json.dumps(report, indent=2))
    return 0 if report["exists"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
