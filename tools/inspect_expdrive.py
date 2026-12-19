#!/usr/bin/env python3
"""Read-only inspection of a mounted EXPDRIVE directory.

EXPDRIVE is the Xbox 360's internal-bay HDD. This computer-side helper
inspects a path the user supplies; it does not detect the console mount,
mount/unmount disks, or write to the target.
Run: python tools/inspect_expdrive.py /path/to/EXPDRIVE
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

REQUIRED_DIRS = (
    "360str2USB",
    "360str2USB/config",
    "360str2USB/downloads",
    "360str2USB/backups",
    "360str2USB/themes",
    "360str2USB/mods",
    "360str2USB/apps",
    "360str2USB/logs",
    "360str2USB/docs",
)


def inspect(path: Path) -> dict:
    report = {
        "tool": "360str2USB EXPDRIVE inspector",
        "mode": "read-only",
        "path": str(path),
        "exists": path.exists(),
        "isDirectory": path.is_dir(),
        "storage": None,
        "requiredDirectories": {},
        "notes": [
            "This is a computer-side path inspection, not a connection to the Xbox 360.",
            "A successful inspection does not verify the console mount point or exploit capability.",
            "No files are created, changed, moved, or deleted.",
        ],
    }
    if not report["isDirectory"]:
        return report

    usage = shutil.disk_usage(path)
    report["storage"] = {
        "totalBytes": usage.total,
        "usedBytes": usage.used,
        "freeBytes": usage.free,
    }
    report["requiredDirectories"] = {
        relative: (path / relative).is_dir() for relative in REQUIRED_DIRS
    }
    report["layoutComplete"] = all(report["requiredDirectories"].values())
    return report


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python inspect_expdrive.py /path/to/EXPDRIVE", file=sys.stderr)
        return 2

    path = Path(sys.argv[1]).expanduser()
    report = inspect(path)
    print(json.dumps(report, indent=2))
    if not report["isDirectory"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
