# SPDX-License-Identifier: MIT
"""The computer's side: the macropad is a keyboard, media keys and a mouse on one USB cable."""

import time

import supervisor
import usb_hid
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.mouse import Mouse

from .shortcuts import codes_for


class Computer:
    def __init__(self, layout):
        self.layout = layout
        self.keyboard = None
        self.media = None
        self.mouse = None
        self.held = {}

    @property
    def connected(self):
        """True when a computer is listening. On a phone charger this stays False."""
        if not supervisor.runtime.usb_connected:
            self.keyboard = None
            self.held = {}
            return False
        if self.keyboard is None:
            self.keyboard = Keyboard(usb_hid.devices)
            self.media = ConsumerControl(usb_hid.devices)
            self.mouse = Mouse(usb_hid.devices)
        return True

    def press(self, action):
        """Start an action when a key goes down."""
        if not self.connected:
            return
        try:
            self._press(action)
        except OSError:
            # The computer is asleep or just went away: the key is lost, the macropad goes on.
            self.held = {}

    def release(self, action):
        """End an action when the key comes up."""
        if not self.connected:
            return
        try:
            if action[0] == "keys":
                self._let_go(action[1])
            elif action[0] == "media":
                self.media.release()
            elif action[0] == "mouse":
                self.mouse.release(action[1])
        except OSError:
            self.held = {}

    def tap(self, action):
        """Press and release at once, for the knob and for lists."""
        self.press(action)
        self.release(action)

    def _press(self, action):
        kind = action[0]
        if kind == "keys":
            self._hold(action[1])
        elif kind == "media":
            self.media.press(action[1])
        elif kind == "mouse":
            self.mouse.press(action[1])
        elif kind == "wheel":
            self._hold(action[2])
            self.mouse.move(wheel=action[1])
            self._let_go(action[2])
        elif kind == "text":
            for sign in action[1]:
                codes = codes_for(sign, self.layout)
                self._hold(codes)
                self._let_go(codes)
        elif kind == "wait":
            time.sleep(action[1])
        elif kind == "list":
            for step in action[1]:
                self._press(step)
                self.release(step)

    # Two keys of the macropad may use the same CTRL: it is released with the last of them.
    def _hold(self, codes):
        if not codes:
            return
        for code in codes:
            self.held[code] = self.held.get(code, 0) + 1
        self.keyboard.press(*codes)

    def _let_go(self, codes):
        finished = []
        for code in codes:
            count = self.held.get(code, 0) - 1
            if count > 0:
                self.held[code] = count
            else:
                self.held.pop(code, None)
                finished.append(code)
        if finished:
            self.keyboard.release(*finished)
