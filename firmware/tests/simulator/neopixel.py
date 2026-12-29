"""Stand-in for the RGB lights."""

GRB = "GRB"
last = None


class NeoPixel:
    def __init__(self, pin, count, *, brightness=1.0, auto_write=True, pixel_order=None):
        global last
        self.pin = pin
        self.values = [(0, 0, 0)] * count
        self.shown = list(self.values)
        last = self

    def __setitem__(self, index, colour):
        assert all(isinstance(value, int) and 0 <= value <= 255 for value in colour)
        self.values[index] = colour

    def show(self):
        self.shown = list(self.values)
