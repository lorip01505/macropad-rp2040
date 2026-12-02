# RP2040 Full-Custom Mini Macro-Pad

![RP2040 Mini Macro-Pad Showcase](docs/images/macropad_showcase.gif)

A **full-custom USB-C mechanical macro-pad** designed from scratch around a **bare RP2040 (`QFN-56`) microcontroller** in **KiCad 10.0**, optimized for **JLCPCB Single-Side Economic PCBA**, housed in a parametric **dual-slope (`9°` + `35°`) 3D-printed enclosure** built in **CadQuery**, and running **CircuitPython + KMK** with a full-color **1.14" IPS (`ST7789`)** display.

---

## Key Features

- **Bare `RP2040` Core:** `QFN-56` MCU + `16 MB` QSPI Flash (`W25Q128JVSIQ`) + `12 MHz` crystal + `AMS1117-3.3` LDO + `USB-C` (`5.1 kΩ` CC resistors + `USBLC6-2SC6` ESD protection) + `BOOT` / `RESET` buttons.
- **6 Hot-Swap Mechanical Keys:** Kailh MX hot-swap sockets (`19.05 mm` pitch) in a `2×3` anti-ghosting diode matrix (`1N4148W`).
- **Rotary Encoder + Click:** `EC11` encoder with a custom 3D-printed low-profile knurled `Ø 19 mm` knob.
- **1.14" Color IPS Display (`240 × 135`, `ST7789`):** Driven over hardware `SPI1` (`GP5, GP7–GP11`) with a live 2×3 shortcut grid and profile banner, mounted in a **`35°` angled visor**.
- **Status RGB + Expansion:** Reverse-mount `SK6812MINI-E` RGB LED (`GP6`) shining through a milled PCB light window + `Qwiic / STEMMA QT` I2C1 expansion port (`GP18/GP19`).
- **Manufacturing Verified:** **`ERC = 0 Errors`** · **`DRC = 0 Errors, 0 Unconnected, 0 Parity`** · 100% SMD on `B.Cu` (51 parts) for single-side JLCPCB PCBA.

---

## Repository Structure

| Folder | Contents |
|---|---|
| `hardware/` | KiCad 10.0 source project (`.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, `fp-lib-table`) |
| `libs/` | Custom Kailh MX hot-swap footprint (`CPG151101S11`) & custom `.step` 3D models |
| `production/` | Ready-to-order JLCPCB files: `gerbers_macropad_rp2040.zip`, `bom_jlcpcb.csv`, `cpl_jlcpcb.csv` |
| `cad/` | Ready-to-print `.stl` files, FeatureWorks-ready `.step` parts, `macropad_complete_assembly.step`, and parametric `build_enclosure_cadquery.py` |
| `firmware/` | Ready-to-copy CircuitPython + KMK firmware (`boot.py`, `code.py`) with 3 switchable profiles |

---

## Hardware & CAD Gallery

| Assembled 3D Studio Render (`1.14"` Color IPS) | 3D Exploded Assembly (Real PCB + 2-Piece Case) |
|---|---|
| ![Assembled](docs/images/01_hero_assembled.png) | ![Exploded](docs/images/05_exploded_3d.png) |

| Top 3D PCB (User Side — 8-Pin IPS Header) | Bottom 3D PCB (JLCPCB Single-Side PCBA) |
|---|---|
| ![PCB Top](docs/images/03_pcb_top_3d.png) | ![PCB Bottom](docs/images/04_pcb_bottom_3d.png) |

| KiCad 10 Schematic (`0 ERC Errors`) |
|---|
| ![Schematic](docs/images/02_schematic.png) |

---

## Quick Build Guide

1. **Order the PCB on JLCPCB:** Upload `production/gerbers_macropad_rp2040.zip`, enable **Economic PCBA → Bottom Side**, upload `bom_jlcpcb.csv` & `cpl_jlcpcb.csv`, and verify orientations in the JLCPCB 3D viewer.
2. **Additional Parts:** `1×` `1.14"` `240×135` `ST7789` SPI 8-pin IPS display, `1×` `EC11` rotary encoder, `6×` Cherry MX/Gateron switches + `1u` keycaps, `4×` `M3 × 10–12 mm` screws (+ optional M3 brass inserts).
3. **3D Print the Case:** Slice `cad/enclosure_base.stl`, `cad/enclosure_top.stl`, and `cad/knob_ec11.stl` (PLA/PETG, `0.2 mm` layer height).
4. **Flash Firmware:** Plug in via USB-C (hold `BOOT` + tap `RESET` if needed), drag the **CircuitPython for Raspberry Pi Pico** `.uf2` onto `RPI-RP2`, then copy `firmware/boot.py`, `firmware/code.py`, `kmk/`, `neopixel.mpy`, `adafruit_st7789.mpy`, and `adafruit_display_text/` onto `CIRCUITPY`.

> **Keyboard layout note:** the shortcuts in `firmware/code.py` are defined for the **US keyboard layout** (KMK sends physical key positions). On other layouts (e.g. Italian) symbol keys such as `/`, `` ` ``, `=` and `-` land on different characters: test each shortcut and adjust the `KC.*` codes if needed.

---

## License

- **Firmware & Python Scripts** (`firmware/`, `cad/build_enclosure_cadquery.py`): **MIT License**
- **Hardware, PCB & 3D CAD** (`hardware/`, `libs/`, `production/`, `cad/*.step`, `cad/*.stl`): **CC BY-NC-SA 4.0** (free for personal & educational builds with credit; no commercial selling without permission).

See [LICENSE](LICENSE) for full details.
