# SPDX-License-Identifier: MIT
"""The 1.47 inch display: 320 x 172 pixels, ST7789V3 controller."""

import busdisplay
import busio
import displayio
import fourwire
import pwmio
import supervisor
import terminalio
from adafruit_bitmap_font import bitmap_font
from adafruit_display_text.bitmap_label import Label
from vectorio import Rectangle

from . import pins

# Start-up values given by the maker of the module.
# Each line: command, number of values (+0x80 when a pause follows), values, pause in ms.
START_UP = (
    b"\x01\x80\x96"
    b"\x36\x01\x00"
    b"\x3a\x01\x55"
    b"\xb2\x05\x0c\x0c\x00\x33\x33"
    b"\xb7\x01\x35"
    b"\xbb\x01\x35"
    b"\xc0\x01\x2c"
    b"\xc2\x01\x01"
    b"\xc3\x01\x13"
    b"\xc4\x01\x20"
    b"\xc6\x01\x0f"
    b"\xd0\x02\xa4\xa1"
    b"\xe0\x0e\xf0\x00\x04\x04\x04\x05\x29\x33\x3e\x38\x12\x12\x28\x30"
    b"\xe1\x0e\xf0\x07\x0a\x0d\x0b\x07\x28\x33\x3e\x36\x14\x14\x29\x32"
    b"\x21\x00"
    b"\x11\x80\x78"
    b"\x29\x80\x14"
)

# Places in the palette.
BLACK = 0
TILE = 1
ACCENT = 2
GREY = 3

DARK_TEXT = 0x0B120C
LIGHT_TEXT = 0xF2F6F1
RED_TEXT = 0xFF7A6B

TILE_WIDTH = 94
TILE_HEIGHT = 42
TRACK_X = 116
TRACK_WIDTH = 190
HANDLE_WIDTH = 40


def measure(font, text):
    """Width of a text in pixels."""
    font.load_glyphs(text)
    glyphs = [font.get_glyph(ord(sign)) for sign in text]
    return sum(glyph.shift_x for glyph in glyphs if glyph is not None)


class Text:
    """A line of text whose capitals are centred on a height, with or without accents."""

    def __init__(self, page, font, x, middle, colour, align=0.0):
        self.font = font
        self.x = x
        self.middle = middle
        self.label = Label(
            font, text=" ", color=colour, base_alignment=True,
            anchor_point=(align, -1.0), anchored_position=(x, middle))
        page.append(self.label)

    def write(self, text, width, font=None):
        """Set the text; letters that do not fit in the width are left out."""
        font = font or self.font
        while len(text) > 1 and measure(font, text) > width:
            text = text[:-1]
        font.load_glyphs("H")
        if self.label.font is not font:
            self.label.font = font
        self.label.text = text or " "
        self.label.anchored_position = (self.x, self.middle + (font.get_glyph(ord("H")).height + 1) // 2)

    def colour(self, colour):
        self.label.color = colour


class Screen:
    def __init__(self, brightness, upside_down=False):
        release_previous_display()
        spi = busio.SPI(clock=pins.LCD_CLK, MOSI=pins.LCD_DIN)
        bus = fourwire.FourWire(
            spi,
            command=pins.LCD_DC,
            chip_select=pins.LCD_CS,
            reset=pins.LCD_RST,
            baudrate=24_000_000,
        )
        self.display = busdisplay.BusDisplay(
            bus,
            START_UP,
            width=320,
            height=172,
            colstart=34,
            rotation=90 if upside_down else 270,
            auto_refresh=False,
        )
        # If the program stops, the reason is readable on the display.
        supervisor.runtime.display = self.display

        self.backlight = pwmio.PWMOut(pins.LCD_BL, frequency=2000, duty_cycle=0)
        self.brightness = max(1, min(100, brightness))
        self.lit = 0

        self.palette = displayio.Palette(4)
        self.palette[BLACK] = 0x060906
        self.palette[TILE] = 0x1C261E
        self.palette[ACCENT] = 0x9FE870
        self.palette[GREY] = 0x4A564C

        self.big = bitmap_font.load_font("fonts/title.pcf")
        self.medium = bitmap_font.load_font("fonts/key.pcf")
        self.small = bitmap_font.load_font("fonts/small.pcf")
        self.changed = True
        self.turns = 0
        self.build()

    # ---- drawing ------------------------------------------------------
    def box(self, x, y, width, height, radius, colour):
        shape = Rectangle(
            pixel_shader=self.palette, x=x, y=y, width=width, height=height,
            radius=radius, color_index=colour,
        )
        self.page.append(shape)
        return shape

    def build(self):
        self.page = displayio.Group()
        self.box(0, 0, 320, 172, 0, BLACK)

        self.box(14, 9, 42, 27, 8, ACCENT)
        self.number = Text(self.page, self.medium, 35, 22, DARK_TEXT, 0.5)
        self.title = Text(self.page, self.big, 66, 22, LIGHT_TEXT)
        self.dot = self.box(296, 18, 9, 9, 4, GREY)

        self.tiles = []
        self.names = []
        for index in range(6):
            x = 12 + (index % 3) * 101
            y = 44 + (index // 3) * 48
            self.tiles.append(self.box(x, y, TILE_WIDTH, TILE_HEIGHT, 8, TILE))
            self.names.append(
                Text(self.page, self.medium, x + TILE_WIDTH // 2, y + TILE_HEIGHT // 2, LIGHT_TEXT, 0.5))

        self.knob = Text(self.page, self.small, 16, 152, LIGHT_TEXT)
        self.box(TRACK_X, 148, TRACK_WIDTH, 8, 4, TILE)
        self.handle = self.box(TRACK_X, 148, HANDLE_WIDTH, 8, 4, ACCENT)
        self.display.root_group = self.page

    # ---- what the program shows ----------------------------------------
    def show_profile(self, number, profile):
        self.palette[ACCENT] = profile.colour
        self.number.write("%02d" % (number + 1), 38)
        self.title.write(profile.name, 222)
        # The same size for the six keys: the small one when any of them needs it.
        room = TILE_WIDTH - 6
        widest = max(measure(self.medium, label) for label in profile.labels)
        for name, label in zip(self.names, profile.labels):
            name.write(label, room, self.medium if widest <= room else self.small)
        self.show_knob(profile)

    def show_knob(self, profile):
        self.knob.colour(profile.colour)
        self.knob.write(profile.knob_label, TRACK_X - 24)
        self.handle.width = HANDLE_WIDTH
        self.turn(0)

    def turn(self, steps):
        """Move the handle with the knob; it starts again from the left after the end."""
        self.turns = (self.turns + steps * 10) % (TRACK_WIDTH - HANDLE_WIDTH + 1)
        self.handle.x = TRACK_X + self.turns
        self.changed = True

    def show_level(self, name, percent):
        """Use the bar at the bottom as a level, 0 to 100."""
        self.knob.write(name, TRACK_X - 24)
        self.handle.x = TRACK_X
        self.handle.width = 8 + (TRACK_WIDTH - 8) * percent // 100
        self.changed = True

    def press(self, index, down):
        self.tiles[index].color_index = ACCENT if down else TILE
        self.names[index].colour(DARK_TEXT if down else LIGHT_TEXT)
        self.changed = True

    def show_connected(self, connected):
        colour = ACCENT if connected else GREY
        if self.dot.color_index != colour:
            self.dot.color_index = colour
            self.changed = True

    def show_error(self, message):
        """Full page with a sentence, for mistakes in config.py."""
        self.page = displayio.Group()
        self.box(0, 0, 320, 172, 0, BLACK)
        Text(self.page, self.big, 16, 26, RED_TEXT).write("CONFIG.PY", 288)
        for row, line in enumerate(wrap(message, 23)[:5]):
            self.page.append(Label(terminalio.FONT, text=line, color=LIGHT_TEXT, scale=2, x=16, y=60 + row * 25))
        self.display.root_group = self.page
        self.changed = True

    # ---- light and refresh ---------------------------------------------
    def light(self, percent):
        percent = max(0, min(100, percent))
        if percent != self.lit:
            self.lit = percent
            self.backlight.duty_cycle = 65535 * percent * self.brightness // 10000

    def update(self):
        """Send the changes, if any, to the display."""
        if self.changed:
            self.changed = False
            self.display.refresh()


def release_previous_display():
    """After a reload the display of the previous run still holds its pins."""
    previous = supervisor.runtime.display
    if previous is not None:
        if hasattr(previous, "deinit"):
            previous.deinit()
        else:
            displayio.release_displays()


def wrap(message, width):
    """Split a sentence into lines of at most `width` signs."""
    lines = [""]
    for word in message.split(" "):
        if lines[-1] and len(lines[-1]) + 1 + len(word) > width:
            lines.append("")
        lines[-1] = (lines[-1] + " " + word).strip()
    return lines
