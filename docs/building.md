# Building it and switching it on

> [!WARNING]
> The soldering iron burns, and a wrong joint can damage the board or your computer. You do this **at your own risk**.
> No warranty, no liability: [disclaimer](../README.md#disclaimer).

About an hour and a half. Easy: 15 solder joints, all on large holes.

## What you need

**From JLCPCB:** the board with all the small parts already on it.

**To buy:**

| Quantity | Part | Notes |
|---:|---|---|
| 6 | MX style switches | any brand, 3 or 5 pins. They plug in, no soldering |
| 6 | 1u keycaps for MX switches | any profile |
| 1 | EC11 encoder with push switch | D shaft, **15 mm** long, 20 detents |
| 1 | **Waveshare 1.47inch LCD Module** (SKU 22224) | with its 8-wire cable |
| 4 | M3 heat-set inserts, **4 mm** long, about 4.6 mm outside | for the 4.0 mm holes of the case |
| 2 | M3 × 10 **countersunk** screws (ISO 10642) | front |
| 2 | M3 × 16 **countersunk** screws (ISO 10642) | back |
| 4 | M2 × 8 screws | for the display |
| 4 | 8 mm adhesive rubber feet | |
| 1 | USB-C **data** cable | many cheap cables only carry power |

**Tools:** soldering iron, solder, side cutters, screwdriver, and a multimeter if you can.

**To print:** the five parts of the case, see [`enclosure/README.md`](../enclosure/README.md).

## 1. Check before connecting anything

The component side has three round pads with a name: `5V`, `GND`, `3V3`.
Set the multimeter to **continuity** (the symbol that beeps) and touch:

| From | To | It must |
|---|---|---|
| `GND` | `5V` | **not** beep |
| `GND` | `3V3` | **not** beep |
| `5V` | `3V3` | **not** beep |

A short beep at the start is normal: the capacitors are charging. If it goes on, **do not connect the board** and look for solder
between two pins. Repeat this check after each soldering step: it is your real insurance.

## 2. First power-up, bare board

1. Connect the board to a computer. A USB port or a hub is better than a powerful charger.
2. The **green light** comes on.
3. Multimeter on **DC volts**, black probe on `GND`:

| Pad | Right value |
|---|---|
| `5V` | 4.6 to 5.2 V |
| `3V3` | 3.2 to 3.4 V |

4. Touch the processor and the regulator: they must stay **barely warm**.

**If the light stays off, a value is wrong or something is hot, unplug the cable at once.** A self-resetting fuse protects board and
computer, but a fault should not stay powered. Wait a minute and go back to step 1.

## 3. The firmware

Load it now, while the board is easy to handle: follow [the firmware guide](firmware.md), then come back.

## 4. Encoder

It goes on the side **without components**.

1. Push it in until it sits flat.
2. Solder **one pin**, check that it is straight, then solder the others.
3. Solder the two large tabs as well: they are what holds the knob.

## 5. Display

1. Cut the display cable about **7 cm** from the white connector and strip 3 mm of each wire.
2. Put the printed spacer on the board, then the display, screen up and connector towards the USB socket.
3. Fix it from below with the four M2 × 8 screws. Finger tight is enough.
4. Plug the connector in and solder the wires into the named holes, **one at a time, reading the names**:

| Hole | `VCC` | `GND` | `DIN` | `CLK` | `CS` | `DC` | `RST` | `BL` |
|---|---|---|---|---|---|---|---|---|

The same names are printed on the display. Wire colours change from batch to batch: trust the names.

5. Repeat the check of step 1, then connect the USB cable: the display comes on.

## 6. Heat-set inserts

Iron at 220 °C (PLA) or 250 °C (PETG). Put each insert on its hole and let it sink **without pushing hard** until it is flush:
two in the back corners of the shell, two under the switch plate.

## 7. Closing the case

1. Drop the switch plate into the shell **from above**: it stops on the sloped seat.
2. Turn the shell over and put the board in, with the USB socket in its opening.
3. Put the translucent base on top.
4. Fit the screws: the **short** ones at the front, the **long** ones at the back. Stop when you feel resistance.
5. Stick the four feet on.
6. Turn it over, press the switches straight in until they click, then add keycaps and knob.

> The two metal pins of each switch go towards the **back**. Check that they are straight; tweezers fix a bent one.

## If something does not work

| Problem | Look at |
|---|---|
| The computer sees nothing | the cable: try one that surely carries data |
| A key does nothing | take the switch out and check for a bent pin |
| Display black, lights on | the wires `VCC`, `GND` and `BL`, then the others |
| Picture upside down | set `SCREEN_UPSIDE_DOWN = True` in `config.py` |
| Knob works backwards | set `KNOB_REVERSED = True` in `config.py` |
| Two clicks for one step | set `KNOB_STEPS = 2` in `config.py` |
| You want to start over | hold `BOOT` from below with a paper clip while you connect the cable |
