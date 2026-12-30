# Power supply simulations

> [!WARNING]
> These are calculations on models, **not a guarantee of safety**.
> No warranty, no liability: [disclaimer](../../README.md#disclaimer).

SPICE (ngspice, the engine inside KiCad) answers one question: can this board damage itself, or what it is plugged into?

![Simulation results](simulation-results.png)

| Test | Circuit file | Result |
|---|---|---|
| Plugging in a live USB cable, v1 board | `00_v1_hot_plug_*.cir` | 5 V rail peaks at **7.0 V** (typical cable) and **8.6 V** (worst cable). The LEDs are rated 5.5 V. |
| Same test, v2 board | `01_hot_plug_*.cir` | **5.2 V** typical, **5.4 V** worst. With an unusually low capacitor resistance: 6.0 V. |
| Start-up, display and RP2040 connected | `02_start_up.cir` | 3.3 V ready in 0.1 ms, no overshoot. |
| Dead short on 5 V, PC port | `03_short_on_5V_weak_port.cir` | 2.9 A for 0.8 s, then the resettable fuse opens: 146 mA. |
| Dead short on 5 V, strong charger | `04_short_on_5V_strong_charger.cir` | 8.4 A for 0.09 s, then 141 mA. |
| Dead short on 3.3 V | `05_short_on_3V3.cir` | The regulator limits at 1.1 A and enters thermal shutdown. |

## What changed from v1

- **Tantalum input capacitor.** A ceramic capacitor and the cable inductance ring like a bell. The tantalum's own resistance damps the ringing.
- **Resettable fuse** (0.5 A hold) between the connector and the board.
- **TVS diode** on 5 V for what the first two do not catch.

## Honest limits

- These are models with values from the datasheets and assumed cables (0.8 to 1.5 uH, 0.1 to 0.2 ohm). They are not measurements.
- A short on 3.3 V does not trip the fuse. The regulator protects itself, but its chip runs at about 165 degrees C: unplug the board. This can only come from a damaged part or a wiring mistake on the Qwiic port.
- Fuse and regulator temperatures use one thermal time constant each. Real parts will differ by tens of percent.

## Run them again

Open any `.cir` file with ngspice, or in KiCad with the simulator, and run a transient analysis:

```
tran 0.05u 80u        # 00, 01
tran 0.2u 600u        # 02
tran 1m 3             # 03
tran 0.5m 1           # 04
tran 10m 90           # 05
```
