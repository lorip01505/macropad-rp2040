# How it is made

> [!WARNING]
> You use this **at your own risk**. No warranty, no liability: [disclaimer](../README.md#disclaimer).

Notes for those who want to understand the board, change it or learn from it.

```mermaid
flowchart LR
    USB[USB-C] --> F[Fuse 0.5 A] --> R5[5 V]
    R5 --> REG[Regulator 3.3 V] --> MCU[RP2040 + 16 MB flash]
    R5 --> L[6 RGB lights]
    USB <-- data --> P[ESD protection] <--> MCU
    MCU --> LCD[1.47 in display]
    MCU --> L
    K[6 keys] --> MCU
    E[Knob] --> MCU
    MCU <--> Q[Qwiic port]
```

## Power

Everything runs from the 5 V of the USB port. Three parts guard it:

- **F1**, a resettable fuse. It opens when something draws too much and closes again after it cools down.
- **C1**, a *tantalum* capacitor. A cable plugged into a live port makes the voltage ring like a bell; the small resistance inside
  the tantalum absorbs it. A ceramic capacitor would let it reach 7 or 8 V.
- **D1**, a TVS diode, which cuts what the first two let through.

**U1** protects the USB data lines from static electricity. The two 5.1 kΩ resistors on the USB-C socket tell a charger to give
the plain 5 V. The [simulations](../hardware/simulation/README.md) show what happens when things go wrong, including the one case
where you should unplug the cable.

The lights get their 5 V through a diode (**D9**). It lowers their supply a little, so that the 3.3 V signal of the processor is
always high enough for them.

## Processor

The circuit follows the
[hardware design guide of the RP2040](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf). Each supply pin
has its own capacitor at 1 to 2.4 mm of copper. The crystal is the one that Raspberry Pi recommends, 4.4 mm away. The USB lines
are about 18 and 20 mm long, over an unbroken ground plane.

For CircuitPython the board is a *Raspberry Pi Pico*, so the ready-made build works.

## Pins

| Function | Pins |
|---|---|
| Keys 1 to 6 | GP11, GP7, GP3, GP10, GP8, GP4 |
| Knob A, B, push | GP0, GP1, GP2 |
| RGB lights | GP12 |
| Display `CLK DIN CS DC RST BL` | GP22, GP23, GP24, GP25, GP26, GP27 |
| Qwiic `SDA SCL` | GP16, GP17 |

Each key has its own pin and closes to ground. With six keys a matrix would save nothing and would need diodes.
The order of the pins looks random because it follows the shortest tracks on the board.

## Board

62 × 70.5 mm, two layers, 1.6 mm. All the parts that a machine mounts are on the bottom, so that JLCPCB assembles one side only.
The top is almost all ground copper. The limits are those of the cheapest JLCPCB process, written in
`hardware/macropad-rp2040.kicad_dru`, so KiCad checks them by itself.

## Adding something

The **Qwiic** socket on the left takes any I²C module with that connector, without soldering:

```python
import board, busio
i2c = busio.I2C(scl=board.GP17, sda=board.GP16)
```

The two small pads marked `SWD` are for a debugger, if you write your own firmware in C. With the USB socket up and the parts
facing you, `SWCLK` is on the left and `SWDIO` on the right.
