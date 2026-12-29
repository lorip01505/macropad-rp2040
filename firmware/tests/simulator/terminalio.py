"""Stand-in for the built-in font, 6 x 12 pixels."""

from PIL import Image, ImageDraw, ImageFont

from displayio import Bitmap
from fontio import Glyph


class BuiltinFont:
    def __init__(self):
        self.source = ImageFont.load_default_imagefont()
        self.glyphs = {}

    def get_bounding_box(self):
        return (6, 12, 0, -2)

    def get_glyph(self, code):
        if code not in self.glyphs:
            picture = Image.new("1", (6, 12), 0)
            ImageDraw.Draw(picture).text((0, 0), chr(code) if code < 256 else "?", fill=1, font=self.source)
            bitmap = Bitmap(6, 12, 2)
            for y in range(12):
                for x in range(6):
                    bitmap[x, y] = 1 if picture.getpixel((x, y)) else 0
            self.glyphs[code] = Glyph(bitmap, 0, 6, 12, 0, -2, 6, 0)
        return self.glyphs[code]


FONT = BuiltinFont()
