<div align="center">

# Macropad RP2040

**Six keys, a knob, a colour display and light under the base. Designed from the bare chip up.**

![Macropad RP2040](docs/images/macropad.gif)

[![Checks](https://github.com/lorip01505/macropad-rp2040/actions/workflows/checks.yml/badge.svg)](https://github.com/lorip01505/macropad-rp2040/actions/workflows/checks.yml)
![KiCad 10](https://img.shields.io/badge/KiCad-10-314CB0)
![SOLIDWORKS](https://img.shields.io/badge/SOLIDWORKS-2024-DA291C)
![CircuitPython 11](https://img.shields.io/badge/CircuitPython-11-652F8E)
![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--NC--SA-9FE870)

[Leggi in italiano](README.it.md) · [Video](docs/images/macropad.mp4) · [Order the board](docs/ordering.md) · [Build it](docs/building.md) · [Firmware](docs/firmware.md)

</div>

> **Status: ready to order, not built yet.** The board passes every electrical and layout rule, the power supply is simulated, the case
> is checked against the 3D model of the board and the firmware runs on a simulated macropad. Nobody has soldered one so far:
> if you are the first, please [tell us how it went](../../issues/new/choose).

> [!WARNING]
> **You build it and use it at your own risk.** No warranty, no liability: read the [disclaimer](#disclaimer) first.

## What it does

- **Six mechanical keys** with hot-swap sockets: change the switches without soldering.
- **A knob** for zoom, volume or scrolling. Press it to change profile, hold it to set the light.
- **A 1.47 inch colour display** that shows what each key does right now.
- **Light under the base** that takes the colour of the profile and answers to keys and knob.
- **One text file** to change everything. No program to install, no driver.
- **A Qwiic port** on the side for sensors and other modules.

Profiles for SOLIDWORKS, Siemens NX, media and VS Code are ready to use.

![What the display shows](docs/images/display.png)

## Inside

![Exploded view](docs/images/exploded.jpg)

| | |
|---|---|
| Size | 67 × 75 mm, from 18 to 27 mm high, tilted by 7° |
| Processor | RP2040, two cores at 125 MHz, 16 MB of memory |
| Board | 62 × 70.5 mm, 2 layers, all machine-mounted parts on one side |
| Display | Waveshare 1.47", 320 × 172 pixels, IPS |
| Keys | 6 MX style, 19.05 mm pitch, hot-swap |
| Light | 6 RGB LEDs behind a translucent base |
| Connection | USB-C |
| Case | 5 printed parts, no supports, 4 screws |

| Component side | Top side |
|---|---|
| ![Component side](docs/images/pcb-bottom.png) | ![Top side](docs/images/pcb-top.png) |

## Make one

1. **[Order the board](docs/ordering.md)** from JLCPCB: about 53 USD plus shipping and taxes for five boards, two of them assembled.
2. **[Print the case](enclosure/README.md)**: five parts, 40 g of plastic, less than two hours on a fast printer.
3. **[Build it](docs/building.md)**: 15 easy solder joints and four screws, with the checks to do before the first power-up.
4. **[Load the firmware](docs/firmware.md)** and make the keys yours.

Beyond the board you need switches, keycaps, an encoder, the display and a few screws: about 30 EUR, listed in the building guide.

## Is it safe to plug in?

That was the first question for this version. A resettable fuse, a surge clamp and static protection sit between the computer and the
board, and the worst cases were simulated:

| What happens | Result |
|---|---|
| The cable is plugged into a live port | 5.2 V at most with a normal cable, and the parts accept 5.5 V |
| A short circuit on the 5 V line | the fuse opens and leaves 0.15 A |
| A short circuit on the 3.3 V line | the regulator limits the current and heats up: unplug the cable |

Simulations are not measurements and **not a guarantee**: [circuits, graphs and limits](hardware/simulation/README.md).

## What is in each folder

| Folder | Content |
|---|---|
| [`hardware`](hardware) | KiCad project, footprints, 3D models, simulations |
| [`production`](production) | files to upload to JLCPCB, and the script that makes them |
| [`enclosure`](enclosure) | SOLIDWORKS parts, STEP and files to print |
| [`firmware`](firmware) | what to copy to the macropad, examples, tests |
| [`docs`](docs) | guides, and [how it is made](docs/design.md) |

Version 1.1 is still in the history, under the tag `v1.1`: [here is what changed](CHANGELOG.md).

## Contributing

Build reports, photos, configurations for other programs and corrections to the guides are all welcome: see
[CONTRIBUTING](CONTRIBUTING.md) and the [people behind it](CONTRIBUTORS.md).

## Disclaimer

This is a hobby project, shared for free, **as it is and without any warranty**. Nobody has built version 2 yet.

Ordering, building and using it is your choice and **your responsibility**. As far as the law allows, Lorenzo Pirini and the
contributors are **not liable** for any damage, injury, loss or cost that comes from the files, the guides or a macropad made from
them: a damaged computer, a burn, a wrong order, a faulty board or anything else.

It is not a certified product: it has no CE or FCC marking. Checks and simulations do not guarantee that it is safe. If you are not
sure what you are doing, ask someone who is. The full text is in the [LICENSE](LICENSE).

## License

Firmware and scripts: [MIT](LICENSE). Board, case and documentation: [CC BY-NC-SA 4.0](LICENSE). You can build it, change it and
share it; you cannot sell it without asking.
