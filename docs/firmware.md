# Firmware

> [!WARNING]
> You use this **at your own risk**. No warranty, no liability: [disclaimer](../README.md#disclaimer).

The macropad is a normal USB keyboard for the computer, so it needs no driver. You change its keys by editing a text file.

## First installation

1. Download **CircuitPython 11.0.1 for Raspberry Pi Pico** from
   [circuitpython.org/board/raspberry_pi_pico](https://circuitpython.org/board/raspberry_pi_pico/): a `.uf2` file.
2. **Hold the `BOOT` button** of the board and connect the USB cable. A drive called `RPI-RP2` appears.
3. Drag the `.uf2` file onto it. After a few seconds it disappears and another drive, `CIRCUITPY`, comes up.
4. Copy **everything inside** [`firmware/CIRCUITPY`](../firmware/CIRCUITPY) to that drive, replacing what is there.
5. Unplug the cable and plug it in again.

The labels of the default configuration are in Italian, for an Italian keyboard.
For English and a US keyboard, copy [`firmware/examples/config_us.py`](../firmware/examples/config_us.py) to the drive as `config.py`.

## Using it

| Do this | It does this |
|---|---|
| Press a key | runs the shortcut shown on the display |
| Turn the knob | zoom, volume or scroll, depending on the profile |
| Press the knob | next profile |
| Hold the knob, then turn it | sets the light of the base |

The dot at the top right is coloured when a computer is connected. Display and lights go off after 10 minutes without use;
the first key wakes them and works at once.

## Changing the keys

Open `config.py` on the `CIRCUITPY` drive with any text editor, change it and **save**: the macropad restarts with the new settings.
Each key is a line with the label for the display and the shortcut:

```python
("SAVE", "CTRL+S"),
```

More examples:

```python
("COPY",   "CTRL+C"),                   # keys together
("COMMIT", ["CTRL+SHIFT+G", "TAB"]),    # one after the other
("EMAIL",  "TEXT:name@example.com"),    # types a text
("MUTE",   "MUTE"),                     # media key
("BACK",   "ALT+LEFT"),                 # arrows: UP DOWN LEFT RIGHT
```

The knob has a label, what to do when turned **left** and what to do when turned **right**:

```python
"knob": ("VOLUME", "VOL-", "VOL+"),
```

To add a profile, copy a whole block from `{` to `},` and edit it. All key names are listed at the top of the file.
**A typing mistake** does no harm: the display says which key to fix.

The shortcuts are the **defaults** of each program. If you changed them there, write yours in `config.py`.
`LAYOUT` is the keyboard layout set on the computer: `"it"` or `"us"`.

## For the curious

The program is made of small files in [`firmware/CIRCUITPY/macropad`](../firmware/CIRCUITPY/macropad):

| File | What it does |
|---|---|
| `app.py` | the main loop: keys, knob, profiles, sleep |
| `shortcuts.py` | turns `"CTRL+S"` into key codes for the chosen layout |
| `computer.py` | sends keyboard, media and mouse reports over USB |
| `screen.py` | draws the display |
| `lights.py` | the six RGB lights |
| `pins.py` | where everything is wired |

It also runs without a board, on a simulated macropad:

```
pip install -r firmware/tests/requirements.txt
python -m pytest firmware/tests
```

`firmware/tools/make_pictures.py` saves what the display shows, and `firmware/tools/make_fonts.py` makes the display fonts.
