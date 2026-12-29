# SPDX-License-Identifier: MIT
"""Makes the display fonts from a TrueType family. Runs on a computer, not on the macropad.

    pip install pillow pcffont fonttools
    python tools/make_fonts.py path/to/BarlowSemiCondensed-SemiBold.ttf path/to/BarlowSemiCondensed-Bold.ttf

The family in use is Barlow Semi Condensed, https://github.com/jpt/barlow (SIL Open Font License).
"""

import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from pcffont import PcfFontBuilder, PcfGlyph

OUTPUT = Path(__file__).resolve().parent.parent / "CIRCUITPY" / "fonts"
SIGNS = [chr(code) for code in range(32, 127)] + list("ÀÈÉÌÒÙàèéìòùÄÖÜäöüßÑñÇç°€£§·•…–←→↑↓")


def glyph(font, sign):
    """One sign as rows of 0 and 1, with its place relative to the text line."""
    left, top, right, bottom = font.getbbox(sign, mode="1", anchor="ls")
    width, height = max(1, right - left), max(1, bottom - top)
    picture = Image.new("1", (width, height), 0)
    draw = ImageDraw.Draw(picture)
    draw.fontmode = "1"
    draw.text((-left, -top), sign, fill=1, font=font, anchor="ls")
    rows = [[1 if picture.getpixel((x, y)) else 0 for x in range(width)] for y in range(height)]
    return PcfGlyph(
        name="U+%04X" % ord(sign),
        encodings={ord(sign)},
        character_width=round(font.getlength(sign, mode="1")),
        dimensions=(width, height),
        offset=(left, -bottom),
        bitmap=rows,
    )


def make(source, size, name):
    font = ImageFont.truetype(str(source), size)
    available = TTFont(str(source)).getBestCmap()
    builder = PcfFontBuilder()
    ascent, descent = font.getmetrics()
    builder.config.font_ascent = ascent
    builder.config.font_descent = descent
    # The one layout that the CircuitPython reader accepts.
    builder.config.ms_byte_first = True
    builder.config.ms_bit_first = True
    builder.config.glyph_pad = 4
    for sign in SIGNS:
        if ord(sign) in available:
            builder.glyphs.append(glyph(font, sign))
    OUTPUT.mkdir(exist_ok=True)
    target = OUTPUT / name
    builder.save(target)
    print(f"{target.name}: {len(builder.glyphs)} signs, {target.stat().st_size} bytes")


if __name__ == "__main__":
    semi_bold, bold = Path(sys.argv[1]), Path(sys.argv[2])
    make(bold, 27, "title.pcf")
    make(semi_bold, 22, "key.pcf")
    make(semi_bold, 19, "small.pcf")
