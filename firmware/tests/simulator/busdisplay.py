"""Stand-in for the display: keeps the picture it would show."""

from PIL import Image

last = None


class BusDisplay:
    def __init__(self, bus, init_sequence, *, width, height, colstart=0, rowstart=0, rotation=0, auto_refresh=True):
        global last
        check(init_sequence)
        self.width = width
        self.height = height
        self.rotation = rotation
        self.root_group = None
        self.picture = Image.new("RGB", (width, height))
        self.refreshes = 0
        last = self

    def deinit(self):
        self.root_group = None

    def refresh(self):
        pixels = self.picture.load()

        def put(x, y, scale, colour):
            # The display has 16 bit colour: 5 bits red, 6 green, 5 blue.
            value = ((colour >> 16) & 0xF8, (colour >> 8) & 0xFC, colour & 0xF8)
            for row in range(max(0, y), min(self.height, y + scale)):
                for column in range(max(0, x), min(self.width, x + scale)):
                    pixels[column, row] = value

        self.root_group.paint(put, 0, 0, 1)
        self.refreshes += 1


def check(sequence):
    """Walk the start-up commands: the counts must lead exactly to the end."""
    place = 0
    while place < len(sequence):
        count = sequence[place + 1]
        place += 2 + (count & 0x7F) + (1 if count & 0x80 else 0)
    assert place == len(sequence), "wrong count in the start-up commands"
