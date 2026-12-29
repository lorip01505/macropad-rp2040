# Changelog

## 2.0 - December 2026

A new design. Version 1.1 was never built: a full review found problems with its power supply, assembly and cost.

### Board
- Smaller: 62 x 70.5 mm instead of 70 x 74 mm. Two layers, all components on one side.
- The 5 V rail no longer overshoots when the cable is plugged in: simulated peaks go from 7.0-8.6 V to 5.2-5.4 V.
- Resettable fuse, TVS diode and ESD protection on every USB line.
- Decoupling capacitors next to the RP2040 pins: 1 to 2.4 mm of copper instead of 6 to 11 mm.
- An almost unbroken ground plane, 285 vias, short USB lines.
- Six RGB lights around the board instead of one.
- Socket for a 1.47 inch display instead of 1.14 inch.
- One pin for each key, without diodes.
- Named test pads, and simulations that anyone can run again.

### Case
- New wedge shape with a light band around the base, drawn in SOLIDWORKS.
- Five parts that print without supports, with a ready project for the Bambu Lab P2S.

### Firmware
- Written from scratch for CircuitPython 11, without KMK.
- One readable `config.py`; mistakes are explained on the display.
- Italian and US keyboard layouts.
- The lights answer to keys and knob, and their level is remembered.
- 65 automatic tests on a simulated macropad.

### Files to order
- Fewer *Extended* parts, and part angles compared with the official library.

## 1.1 - December 2026

First public version. Kept in the history of the repository (tag `v1.1`). **Do not order it.**
