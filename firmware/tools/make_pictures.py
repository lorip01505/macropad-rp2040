# SPDX-License-Identifier: MIT
"""Draws what the display shows, by running the real program on the simulated board.

    python tools/make_pictures.py output_folder [examples/config_us.py]
"""

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tests"))

from conftest import Bench                          # noqa: E402  (it also prepares the paths)


def use_config(path):
    """Take the settings from another file instead of CIRCUITPY/config.py."""
    spec = importlib.util.spec_from_file_location("config", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["config"] = module
    spec.loader.exec_module(module)


def main(folder):
    import macropad.app as app
    from PIL import Image, ImageDraw

    folder.mkdir(parents=True, exist_ok=True)
    bench = Bench(app)
    pictures = []

    def save(name):
        picture = bench.display.picture.copy()
        picture.save(folder / (name + ".png"))
        pictures.append(picture)

    save("display-1")
    bench.press(0)
    save("display-1-pressed")
    bench.release(0)
    for number in range(2, len(bench.macropad.profiles) + 1):
        bench.press(6)
        bench.release(6)
        bench.turn(3)
        save("display-%d" % number)
    bench.press(6)
    bench.wait(700)
    save("display-lights")

    # The four profiles side by side, with the round corners of the real display.
    shown = [pictures[1]] + pictures[2:-1]
    scale, gap = 3, 36
    width, height = shown[0].width * scale, shown[0].height * scale
    rows = (len(shown) + 1) // 2
    sheet = Image.new("RGB", (2 * width + 3 * gap, rows * height + (rows + 1) * gap), (13, 17, 23))
    corners = Image.new("L", (width, height), 0)
    ImageDraw.Draw(corners).rounded_rectangle((0, 0, width - 1, height - 1), 28 * scale, fill=255)
    for index, picture in enumerate(shown):
        place = (gap + (index % 2) * (width + gap), gap + (index // 2) * (height + gap))
        sheet.paste(picture.resize((width, height), Image.NEAREST), place, corners)
    sheet.save(folder / "display.png", optimize=True)
    print("saved", len(pictures) + 1, "pictures in", folder)


if __name__ == "__main__":
    # conftest moves to the CIRCUITPY folder: relative paths start from the firmware folder
    if len(sys.argv) > 2:
        use_config((HERE / sys.argv[2]).resolve())
    main((HERE / sys.argv[1]).resolve())
