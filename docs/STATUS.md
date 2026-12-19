# Implementation status

Last updated: initial 360str2USB scaffold.

| Feature | Status | Notes |
|---|---|---|
| EXPDRIVE directory layout | Implemented as files/spec | Must be copied to USB and tested on-console |
| USB configuration | Implemented | JSON schema version 1 |
| USB layout validator | Implemented | Read-only computer-side check |
| Kai's Mod Menu | Specification | Not executable yet |
| DevKit-style menu | Specification | Not a real DevKit environment |
| Internal storage option | Disabled by default | Requires a supported implementation |
| Dashboard switching | Research only | 17559 uses a `dash.xex` executable with associated resources; old Blades/NXE builds need compatibility handling, not a blind file-extension conversion. No switching implementation exists. |
| Modern browser | Not implemented | USB storage alone cannot provide a browser runtime |
| Startup sound | Not implemented | Feasibility unknown |
| 2K/4K 60 FPS | Not supported as a software promise | Xbox 360 hardware/output limitations |
| Console emulation | Not implemented | Per-console feasibility research required |
| Disc tray controls | Not implemented | Mechanical response cannot be guaranteed |

## Legacy dashboard compatibility note

The 17559 dashboard is not a single interchangeable file format. The dashboard program is a Xenon Executable (`.xex`, commonly `dash.xex`) and it relies on supporting resources. Older Blades/NXE dashboard executables were built for older system software. Community documentation describes special compatibility patches/plugins to run them on a 17559 kernel on already-modified consoles. This project must first identify the exact files, versions, dependencies, and supported execution environment. It must not rewrite or convert retail system files blindly, and this is not available on an unmodified retail console just by placing files on USB.

References: [ConsoleMods Microsoft Dashboard](https://consolemods.org/wiki/Xbox_360%3AMicrosoft_Dashboard), [ConsoleMods Getting Started](https://consolemods.org/wiki/Xbox_360%3AGetting_Started), [Free60 System Software](https://free60.org/System-Software/360_System_Software/).

## Next validation steps

1. Copy the `EXPDRIVE/` directory to a USB drive without formatting it.
2. Run the read-only validator on a computer.
3. Check how the Xbox 360 recognizes the configured USB storage.
4. Record the actual filesystem, available capacity, and console-visible folder behavior.
5. Do not proceed to dashboard or NAND modifications based on this scaffold.
