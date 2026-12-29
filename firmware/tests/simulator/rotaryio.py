"""Stand-in for the knob: a test changes the position."""

last = None


class IncrementalEncoder:
    def __init__(self, pin_a, pin_b, divisor=4):
        global last
        self.pins = (pin_a, pin_b)
        self.divisor = divisor
        self.position = 0
        last = self
