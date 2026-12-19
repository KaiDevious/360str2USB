#!/usr/bin/env python3
"""Read-only validator for a mounted 360str2USB EXPDRIVE directory layout.

The historical filename says USB, but EXPDRIVE is the internal-bay HDD.
This tool checks a directory path; it does not communicate with the Xbox 360.
It never formats, writes to, or deletes files on the target drive.
Run: python tools/validate_usb.py /path/to/EXPDRIVE
"""
from __future__ import annotations

import json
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

CONFIG_PATH = Path("360str2USB/config/expdrive.json")
MENUS_PATH = Path("360str2USB/config/menus.json")


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_usb.py /path/to/EXPDRIVE")
        return 2

    root = Path(sys.argv[1]).expanduser()
    if not root.exists() or not root.is_dir():
        print(f"ERROR: drive path does not exist or is not a directory: {root}")
        return 2

    errors: list[str] = []
    for relative in REQUIRED_DIRS:
        if not (root / relative).is_dir():
            errors.append(f"Missing directory: {relative}")

    for relative in (CONFIG_PATH, MENUS_PATH):
        target = root / relative
        if not target.is_file():
            errors.append(f"Missing file: {relative}")
            continue
        try:
            with target.open("r", encoding="utf-8") as handle:
                json.load(handle)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON or unreadable file {relative}: {exc}")

    if errors:
        print("EXPDRIVE validation: FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    print("EXPDRIVE validation: PASSED")
    print("Required folders and JSON configuration files are present.")
    print("This check does not prove Xbox 360 compatibility or code execution.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
