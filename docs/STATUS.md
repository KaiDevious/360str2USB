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
| Dashboard switching | Not implemented | Needs verified execution path and compatible assets |
| Modern browser | Not implemented | USB storage alone cannot provide a browser runtime |
| Startup sound | Not implemented | Feasibility unknown |
| 2K/4K 60 FPS | Not supported as a software promise | Xbox 360 hardware/output limitations |
| Console emulation | Not implemented | Per-console feasibility research required |
| Disc tray controls | Not implemented | Mechanical response cannot be guaranteed |

## Next validation steps

1. Copy the `EXPDRIVE/` directory to a USB drive without formatting it.
2. Run the read-only validator on a computer.
3. Check how the Xbox 360 recognizes the configured USB storage.
4. Record the actual filesystem, available capacity, and console-visible folder behavior.
5. Do not proceed to dashboard or NAND modifications based on this scaffold.
