# Dashboard build identification

Use `tools/identify_dashboard.py` to compare a file's SHA-256 against a catalog of manually verified reference hashes.

```sh
python tools/identify_dashboard.py /path/to/dash.xex
```

To use a catalog at another location:

```sh
python tools/identify_dashboard.py /path/to/dashboard-files --catalog /path/to/dashboard-hash-catalog.json
```

## How identification works

1. The tool calculates SHA-256 for each input file.
2. It compares the digest with entries in `EXPDRIVE/360str2USB/config/dashboard-hash-catalog.json`.
3. It reports a generation and dashboard version only when exactly one catalog entry matches and that entry is marked `verified: true`.
4. Otherwise, the result is `unknown` or `catalog-ambiguity`.

The catalog starts empty intentionally. Do not fill it with guessed hashes or unverified download claims. Record a reference only after its origin and version have been independently checked. Keep the original filename and source notes.

## Important distinction

A SHA-256 match proves the inspected bytes are identical to the cataloged bytes. It does not prove that the file is safe, complete, authentic in a legal/provenance sense, or compatible with a particular console/kernel. The tool does not parse undocumented XEX internals and does not identify a build from the `XEX2` signature alone.

This is an offline, read-only identification aid. It does not download dashboard files or change console storage.
