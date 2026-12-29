# Contributing

Thank you for looking at this project. Questions, build photos and small fixes are all welcome.

## The most useful things right now

1. **Build reports.** Did you order and build one? Open an issue with photos and what went well or badly.
2. **Configurations** for other programs or other keyboard layouts.
3. **Corrections** to the guides: if something was not clear to you, it is not clear.

## Changing the firmware

```
pip install -r firmware/tests/requirements.txt
python -m pytest firmware/tests
```

The tests run the real program on a simulated macropad. Please keep them green, and add one if you add a feature.

- Keep `config.py` readable for people who do not program.
- The program must work with CircuitPython 11 on the *Raspberry Pi Pico* build.

## Changing the board

- Use KiCad 10. The rules in `hardware/macropad-rp2040.kicad_dru` are the limits of JLCPCB's cheapest process: do not loosen them.
- Before you open a pull request run `python production/make_files.py`. It must report **no problems** for the electrical and
  the layout rules, and it updates the files to order.
- New parts need an LCSC code that is in stock, a Basic part when there is one.
- If you touch the power supply, run the circuits in `hardware/simulation` again and update the results.

## Changing the case

- The SOLIDWORKS parts are in `enclosure/solidworks`, drawn in the same coordinates as the circuit board.
- Keep every part printable without supports, and export STEP and STL again.

## Pull requests

One subject for each pull request, with a sentence that says **why**. By contributing you accept the licenses of the project.
