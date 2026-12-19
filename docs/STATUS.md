# Implementation status

Last updated: EXPDRIVE target clarified as the renamed 250 GB internal-bay HDD.

| Feature | Status | Notes |
|---|---|---|
| EXPDRIVE directory layout | Implemented as files/spec | Target is the 250 GB HDD installed in the Xbox 360 Slim HDD bay, not USB storage |
| EXPDRIVE configuration | Implemented | Schema version 2; records internal-HDD target and expected `Hdd1:\\` mount point |
| Directory layout validator | Implemented | Read-only computer-side check of a supplied directory; script retains historical filename `validate_usb.py` |
| EXPDRIVE inspector | Implemented | Read-only report of supplied path, available capacity, and expected folder presence; does not verify Xbox mount point |
| EXPDRIVE storage browser | Implemented | Read-only JSON inventory of project files/folders; reports symlinks without following them |
| Controller-friendly file manager UI | Specification | D-pad/A/B/X/Y navigation and two-pane layout defined; no executable console UI; write actions disabled |
| HDD mount/filesystem verification | Not verified | Must be checked on the actual console; configuration is not proof of access |
| Kai's Mod Menu | Specification | Not executable yet |
| DevKit-style menu | Specification | Not a real DevKit environment |
| Secondary/internal storage option | Disabled by default | Any additional target requires explicit opt-in |
| Dashboard switching | Research only | 17559 uses a `dash.xex` executable with associated resources; old Blades/NXE builds need compatibility handling, not a blind file-extension conversion. No switching implementation exists. |
| Modern browser | Not implemented | Storage alone cannot provide a browser runtime |
| Startup sound | Not implemented | Feasibility unknown |
| 2K/4K 60 FPS | Not supported as a software promise | Xbox 360 hardware/output limitations |
| Console emulation | Not implemented | Per-console feasibility research required |
| Disc tray controls | Not implemented | Mechanical response cannot be guaranteed |

## EXPDRIVE storage target

EXPDRIVE is the user's renamed 250 GB HDD installed in the Xbox 360 Slim's internal HDD bay. It is not a USB flash drive or external USB HDD. The configuration records `Hdd1:\\` as the expected console mount point, which still needs on-console verification.

The computer-side directory validator and EXPDRIVE inspector only check a path supplied by the user. The inspector reports total, used, and free capacity plus expected folder presence. The storage browser lists the project tree and does not follow symbolic links. None of these tools connects to the console, inspects the HDD bay, verifies the console mount point, or proves that an Xbox 360 application can access the drive.

## Legacy dashboard compatibility note

The 17559 dashboard is not a single interchangeable file format. The dashboard program is a Xenon Executable (`.xex`, commonly `dash.xex`) and it relies on supporting resources. Older Blades/NXE dashboard executables were built for older system software. Community documentation describes special compatibility patches/plugins to run legacy dashboard executables on a 17559 kernel on already-modified consoles. This project must first identify the exact files, versions, dependencies, and supported execution environment. It must not rewrite or convert retail system files blindly, and this is not available on an unmodified retail console just by placing files on storage.

References: [ConsoleMods Microsoft Dashboard](https://consolemods.org/wiki/Xbox_360%3AMicrosoft_Dashboard), [ConsoleMods Getting Started](https://consolemods.org/wiki/Xbox_360%3AGetting_Started), [Free60 System Software](https://free60.org/System-Software/360_System_Software/).

## Next validation steps

1. Confirm the Xbox 360 recognizes the 250 GB HDD in the HDD bay.
2. Verify the console-visible storage mount name/path and filesystem behavior without formatting or repartitioning.
3. Confirm the project directory can be placed and read using a supported file-management method.
4. Record available capacity and folder behavior.
5. Do not proceed to dashboard or NAND modifications based on this scaffold.


## Controller-friendly file manager

`EXPDRIVE/360str2USB/config/file-manager-ui.json` defines the planned controller interaction: D-pad navigation, A to open, B to go back, X for actions, Y for details, and LB/RB for paging. The layout uses a folder tree and file list. Copy, move, rename, and delete remain disabled until a verified on-console runtime and safe storage API exist. The specification requires path-traversal protection, no symlink following, confirmation before writes/deletes, no automatic formatting, no NAND access, and preservation of unknown files. This is a specification only, not a working Xbox 360 file manager.


## Browser prototype

| Component | Status | Notes |
|---|---|---|
| Browser file-manager prototype | Implemented (demo only) | `prototype/index.html`; sample data, folder navigation, details view, keyboard controls; no Xbox/HDD connection; read-only |

The prototype is a browser UI demonstration, not a console executable or a live view of EXPDRIVE. No file mutations are implemented.
