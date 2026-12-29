"""Lets the tests run the firmware on a computer: a simulated board stands in for the real one."""

import importlib
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
DRIVE = HERE.parent / "CIRCUITPY"

sys.path.insert(0, str(HERE / "simulator"))
sys.path.append(str(DRIVE))        # after the standard library, which has a module called "code" too
os.chdir(DRIVE)


class Bench:
    """A macropad on the bench, with hands on its keys and a clock that the test moves."""

    def __init__(self, app):
        import busdisplay
        import keypad
        import neopixel
        import rotaryio
        import usb_hid

        self.reports = usb_hid.reports
        self.reports.clear()
        self.macropad = app.Macropad()
        self.keys = keypad.last
        self.knob = rotaryio.last
        self.display = busdisplay.last
        self.lights = neopixel.last
        self.now = app.now_ms()
        self.wait(1000)
        self.reports.clear()

    def wait(self, milliseconds, step=10):
        for _ in range(milliseconds // step):
            self.now += step
            self.macropad.step(self.now)

    def press(self, key):
        self.keys.move(key, True)
        self.wait(10)

    def release(self, key):
        self.keys.move(key, False)
        self.wait(10)

    def turn(self, steps):
        self.knob.position += steps
        self.wait(10)

    def sent(self):
        """What the computer received since the last call."""
        received = list(self.reports)
        self.reports.clear()
        return received


@pytest.fixture
def board():
    """The simulated chip, empty as from the factory."""
    import microcontroller
    import supervisor

    microcontroller.nvm[:] = bytes(b"\xff" * len(microcontroller.nvm))
    supervisor.runtime.usb_connected = True
    supervisor.runtime.display = None
    return microcontroller


@pytest.fixture
def app():
    return importlib.import_module("macropad.app")


@pytest.fixture
def bench(board, app):
    return Bench(app)
