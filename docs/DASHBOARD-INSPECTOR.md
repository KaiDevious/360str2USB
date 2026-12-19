# Dashboard file inspection

The read-only inspector is at `tools/inspect_dashboard.py`.

## Run it

```sh
python tools/inspect_dashboard.py /path/to/dashboard-files
```

It recursively scans a directory (or inspects one file) and prints JSON containing file size, SHA-256, the first four signature bytes, a basic format identification, and caution notes.

## What it recognizes

- `XEX2`: common Xbox 360 XEX executable signature.
- `CON `, `LIVE`, `PIRS`: common Xbox 360 STFS package signatures.

An XEX signature does not identify a dashboard generation by itself. Build identification needs trustworthy version metadata or a known-good reference hash. A filename or extension is not proof of format or compatibility.

## Blades / NXE / 17559

Blades and NXE are older dashboard generations; 17559 is a later dashboard/kernel generation. Their executable and resource sets are not interchangeable by renaming files or changing extensions. Any legacy-dashboard compatibility approach on a modified console is a separate, environment-specific process—not a retail USB feature and not a binary conversion this project currently implements.

## Safety boundaries

- Inspection only: no patching, conversion, extraction, renaming, or writes.
- Keep original files unchanged and make separate backups before any future experiments.
- Do not copy inspected dashboard executables or system resources over the console's installed system files.
- A matching signature or hash is not a guarantee that a file is authentic, complete, compatible, or safe.

The inspector is a research aid, not an exploit, loader, dashboard switcher, or compatibility patch.
