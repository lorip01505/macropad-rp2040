# SPDX-License-Identifier: MIT
"""Six RGB lights under the board, seen through the translucent base."""

import math

import neopixel

from . import pins

# Millimetres from the middle of the back row of keys: right, then towards the back.
LIGHT_PLACES = ((-27.3, 9.0), (-27.3, -7.0), (-12.0, -26.0), (12.0, -26.0), (27.3, -7.0), (27.3, 9.0))
KEY_PLACES = ((-19.0, 0.0), (0.0, 0.0), (19.0, 0.0), (-19.0, -19.0), (0.0, -19.0), (19.0, -19.0))

FRAME = 30          # milliseconds between two frames
BREATH = 6000       # milliseconds of one slow breath


def nearness(key):
    """How much each light answers to one key, from 0 to 1. The nearest always gives 1."""
    squares = [(key[0] - x) ** 2 + (key[1] - y) ** 2 for x, y in LIGHT_PLACES]
    closest = min(squares)
    return [math.exp((closest - square) / 400) for square in squares]


class Lights:
    def __init__(self, level):
        self.pixels = neopixel.NeoPixel(
            pins.LIGHTS, len(LIGHT_PLACES), brightness=1.0, auto_write=False, pixel_order=neopixel.GRB)
        self.level = level                          # 0 to 100, set with the knob
        self.target = (0.0, 0.0, 0.0)
        self.colour = [0.0, 0.0, 0.0]
        self.spark = [0.0] * len(LIGHT_PLACES)      # extra white of each light, fades by itself
        self.weights = [nearness(key) for key in KEY_PLACES]
        self.place = 0
        self.asleep = False
        self.next_frame = 0
        self.sent = None

    def show(self, colour):
        """Move to the colour of a profile, 0xRRGGBB."""
        # The numbers of a colour are made for a display: a LED needs this correction to match it.
        self.target = tuple(
            255 * (((colour >> shift) & 0xFF) / 255) ** 2.2 for shift in (16, 8, 0))

    def press(self, key):
        for index, weight in enumerate(self.weights[key]):
            self.spark[index] = max(self.spark[index], weight)

    def turn(self, steps):
        """A light runs around the base with the knob."""
        self.place = (self.place + (1 if steps < 0 else -1)) % len(self.spark)
        self.spark[self.place] = 1.0

    def update(self, now):
        if now < self.next_frame:
            return
        self.next_frame = now + FRAME

        breath = 0.88 + 0.12 * math.sin(2 * math.pi * (now % BREATH) / BREATH)
        strength = 0.0 if self.asleep else self.level / 100
        strength *= strength                        # the eye sees low levels as brighter
        for channel in range(3):
            self.colour[channel] += (self.target[channel] - self.colour[channel]) * 0.2

        frame = []
        for index, spark in enumerate(self.spark):
            colour = tuple(
                min(255, int((value * breath * (1 - spark) + 255 * spark) * strength)) for value in self.colour)
            frame.append(colour)
            self.spark[index] = spark * 0.86 if spark > 0.02 else 0.0
        if frame != self.sent:
            self.sent = frame
            for index, colour in enumerate(frame):
                self.pixels[index] = colour
            self.pixels.show()
