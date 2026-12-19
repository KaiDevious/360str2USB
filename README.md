# 360str2USB

A USB-first Xbox 360 modding/exploit thing that is just 360str2hax... But usb.. Anyway have fun with this project and give ideas!

> **Status: Foundation / research scaffold.** This repository does not currently contain a working Xbox 360 exploit, dashboard replacement, browser, homebrew loader, or executable mod menu. A USB drive alone cannot bypass Xbox 360 signature enforcement.

## Goals

- Use a USB storage device as the default location for project data.
- Use the volume label `EXPDRIVE` for the intended 250 GB external drive.
- Keep downloads and project files on USB by default; internal storage is opt-in.
- Define a controller-friendly menu layout for Kai's Mod Menu.
- Document compatibility and distinguish confirmed capabilities from ideas.
- Build only against documented, testable interfaces.

## Feature roadmap

### USB foundation
- [x] Define the EXPDRIVE directory layout.
- [x] Add a machine-readable configuration file.
- [x] Add a layout validator for a computer.
- [ ] Test the layout on the target Xbox 360.
- [ ] Verify available free space and filesystem behavior on-console.
- [ ] Add an explicit opt-in internal-storage policy (only if a supported app can access it).

### User interface
- [x] Define Kai's Mod Menu entries and button sequence.
- [x] Define the DevKit-style menu entry and button sequence.
- [ ] Implement a real launcher after a verified execution environment is available.
- [ ] Add themes and settings.
- [ ] Add a guide-menu entry only if a supported dashboard integration exists.

### System ideas (research only)
- [ ] Legacy Blades/NXE dashboard support on 17559 — investigate the actual 17559 dashboard package and executable/resource layout before attempting compatibility work. The dashboard executable is a XEX (commonly `dash.xex`); dashboard resources may use formats such as XZP. Do not assume a simple extension or file conversion makes an old dashboard compatible. Existing community reports describe kernel/API compatibility patches or plugins for running legacy `dash.xex` on a 17559 kernel; this is not a retail-console USB feature and is not implemented here. Preserve original files and validate hashes/versions before any future work.
- [ ] NXE / Blades / 17559 dashboard selection — requires verified compatible dashboard assets and a supported launch path.
- [ ] Custom startup sound — hardware/software support not established.
- [ ] Modern web browser — no supported modern browser runtime is included yet.
- [ ] Disc-tray UI controls — cannot promise instant mechanical response.
- [ ] Performance improvements — must be measured per feature.
- [ ] 2K/4K at 60 FPS — not a realistic software upgrade to Xbox 360 output hardware.
- [ ] Newer/older console emulation — feasibility depends on each system and available hardware.

## EXPDRIVE layout

```
EXPDRIVE/
├── 360str2USB/
│   ├── config/
│   │   ├── expdrive.json
│   │   └── menus.json
│   ├── downloads/
│   ├── backups/
│   ├── themes/
│   ├── mods/
│   ├── apps/
│   ├── logs/
│   └── docs/
└── (other user files are left untouched)
```

The validator in `tools/validate_usb.py` checks this project's expected folders on a computer. It does not format, partition, modify, or delete anything on the drive.

## Important Xbox 360 limitations

- Standard USB storage is not an arbitrary code-execution mechanism.
- Dashboard switching and unsigned homebrew require a separately established, compatible execution environment.
- A modern browser cannot be installed merely by copying browser files to USB.
- The DevKit-style menu in this repository is a UI specification, not an actual Xbox Development Kit mode.
- Do not overwrite NAND, flash firmware, or replace dashboard system files as part of the USB setup.

## Getting started

1. Prepare a USB drive using the Xbox 360's supported storage configuration.
2. Give the drive the volume label `EXPDRIVE` if the host operating system allows it.
3. Copy the contents of the `EXPDRIVE/` folder in this repository to the root of the USB drive.
4. Run `python tools/validate_usb.py /path/to/EXPDRIVE` on a computer to check the directory layout.
5. Keep original files backed up. The validator is read-only.

## Project safety

Only test on consoles and storage devices you own or have permission to use. Treat all exploit ideas as unverified until independently reproduced. Never label a menu mockup, configuration file, or USB folder as a working exploit.
