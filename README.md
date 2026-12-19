# 360str2USB

An Xbox 360 modding and exploit-research project focused on the **EXPDRIVE**, a renamed 250 GB HDD installed in the Xbox 360 Slim's internal HDD bay.

> **Status: Foundation / research scaffold.** This repository does not currently contain a working Xbox 360 exploit, dashboard replacement, browser, homebrew loader, or executable mod menu. A storage device alone cannot bypass Xbox 360 signature enforcement.

## Goals

- Use the internal-bay HDD named `EXPDRIVE` as the default location for project data.
- Keep downloads and project files on EXPDRIVE by default.
- Leave NAND and unrelated system storage untouched.
- Make any future use of other storage an explicit opt-in.
- Define a controller-friendly menu layout for Kai's Mod Menu.
- Document compatibility and distinguish confirmed capabilities from ideas.
- Build only against documented, testable interfaces.

## Feature roadmap

### EXPDRIVE foundation
- [x] Define the EXPDRIVE directory layout.
- [x] Add a machine-readable configuration file.
- [x] Add a read-only layout validator for a mounted directory.
- [x] Add a read-only EXPDRIVE inspector for directory layout and available capacity.
- [x] Add a read-only storage browser for project files and folders.
- [ ] Verify the HDD's console-visible mount point and filesystem behavior.
- [ ] Test the layout on the target Xbox 360.
- [ ] Add a supported on-console storage interface if a verified execution environment becomes available.

### User interface
- [x] Define Kai's Mod Menu entries and button sequence.
- [x] Specify a controller-friendly EXPDRIVE file manager UI and safety rules.
- [x] Define the DevKit-style menu entry and button sequence.
- [ ] Implement a real launcher after a verified execution environment is available.
- [ ] Add themes and settings.
- [ ] Add a guide-menu entry only if a supported dashboard integration exists.

### System ideas (research only)
- [ ] Legacy Blades/NXE dashboard support on 17559 — investigate the actual 17559 dashboard package and executable/resource layout before attempting compatibility work. The dashboard executable is a XEX (commonly `dash.xex`); dashboard resources may use formats such as XZP. Do not assume a simple extension or file conversion makes an old dashboard compatible. Existing community reports describe kernel/API compatibility patches or plugins for running legacy `dash.xex` on a 17559 kernel; this is not a retail-console storage feature and is not implemented here. Preserve original files and validate hashes/versions before any future work.
- [ ] NXE / Blades / 17559 dashboard selection — requires verified compatible dashboard assets and a supported launch path.
- [ ] Custom startup sound — hardware/software support not established.
- [ ] Modern web browser — no supported modern browser runtime is included yet.
- [ ] Disc-tray UI controls — cannot promise instant mechanical response.
- [ ] Performance improvements — must be measured per feature.
- [ ] 2K/4K at 60 FPS — not a realistic software upgrade to Xbox 360 output hardware.
- [ ] Newer/older console emulation — feasibility depends on each system and available hardware.

## EXPDRIVE layout

EXPDRIVE is the user's renamed 250 GB HDD in the Xbox 360 Slim HDD bay. It is **not** a USB flash drive or an external USB HDD.

```
EXPDRIVE: (HDD in the console's HDD bay)
└── 360str2USB/
    ├── config/
    │   ├── expdrive.json
    │   ├── menus.json
    │   ├── dashboard-library.json
    │   └── dashboard-hash-catalog.json
    ├── downloads/
    ├── backups/
    ├── themes/
    ├── mods/
    ├── apps/
    ├── logs/
    └── docs/
```

The configuration records the expected console mount point as `Hdd1:\\`. This is a target setting to verify on the actual console, not proof that a program can currently access the drive. The computer-side validator checks a directory supplied to it; it does not communicate with the Xbox 360 or modify the HDD.

## Storage safety

- Default project storage target: EXPDRIVE (the internal-bay HDD).
- Do not format, repartition, or initialize the HDD automatically.
- Do not delete or overwrite unknown files.
- Do not treat NAND or console system storage as project storage.
- Any future secondary-storage option must require explicit user selection.
- Back up important data before changing the HDD's contents.

## Important Xbox 360 limitations

- Standard storage access is not an arbitrary code-execution mechanism.
- Dashboard switching and unsigned homebrew require a separately established, compatible execution environment.
- A modern browser cannot be installed merely by copying browser files to the HDD.
- The DevKit-style menu in this repository is a UI specification, not an actual Xbox Development Kit mode.
- Do not overwrite NAND, flash firmware, or replace dashboard system files as part of storage setup.

## Getting started

1. Confirm that the 250 GB HDD is installed in the Xbox 360 Slim's HDD bay and is recognized by the console.
2. Preserve existing content; do not format the drive just to apply this project layout.
3. Place the project's `360str2USB/` folder on EXPDRIVE only through a supported file-management method.
4. If checking a mounted copy on a computer, run `python tools/validate_usb.py /path/to/EXPDRIVE`. The script name is historical; it validates a directory layout and does not require USB hardware.
5. Optionally run `python tools/inspect_expdrive.py /path/to/EXPDRIVE` for a read-only capacity and layout report.
6. Run `python tools/storage_manager.py /path/to/EXPDRIVE` to list the project folder contents as JSON.
7. Keep original files backed up. All computer-side tools are read-only.

The controller-friendly file manager is currently a UI specification at `EXPDRIVE/360str2USB/config/file-manager-ui.json`. It defines D-pad navigation, A/B controls, details/actions screens, and safety constraints. It is not an executable Xbox 360 application; write operations remain disabled until a verified execution environment and storage interface exist.

## Project safety

Only test on consoles and storage devices you own or have permission to use. Treat all exploit ideas as unverified until independently reproduced. Never label a menu mockup, configuration file, or storage folder as a working exploit.


## Browser file-manager prototype

A static, read-only visual prototype is available at `prototype/index.html`. It uses sample project entries only and demonstrates folder navigation, selection, item details, and keyboard/controller-style controls. It does not connect to the Xbox 360 or EXPDRIVE, and all write actions are disabled. Open the file directly from the repository's `prototype/` folder or publish it with GitHub Pages if Pages is configured.
