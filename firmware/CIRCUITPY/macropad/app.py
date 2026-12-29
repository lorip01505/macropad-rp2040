# SPDX-License-Identifier: MIT
"""The program: reads keys and knob, talks to the computer, moves display and lights."""

import gc
import time

import keypad
import microcontroller
import rotaryio

import config

from . import pins
from .computer import Computer
from .lights import Lights
from .screen import Screen
from .shortcuts import parse

KNOB_KEY = len(pins.KEYS)       # the push of the knob is read as one more key
HOLD = 600                      # milliseconds: a longer push of the knob opens the light setting
SETTING_TIME = 4000             # milliseconds without a turn that close it
SAVE_AFTER = 5000               # milliseconds before a change is stored, to spare the memory
MARK = 0x5A                     # first byte of the stored settings


class Profile:
    """One entry of PROFILES, checked and ready to use."""

    def __init__(self, entry, number, layout):
        self.name = str(entry.get("name", "PROFILE %d" % number))
        self.colour = entry.get("colour", 0x9FE870)
        self.labels = []
        self.actions = []
        keys = list(entry.get("keys", ()))
        if len(keys) != len(pins.KEYS):
            raise ValueError("%s: write 6 keys, there are %d" % (self.name, len(keys)))
        for index, key in enumerate(keys):
            self.labels.append(str(key[0]))
            self.actions.append(self.check(key[1], layout, "key %d" % (index + 1)))
        self.knob_label, left, right = entry.get("knob", ("", "NONE", "NONE"))
        self.left = self.check(left, layout, "knob left")
        self.right = self.check(right, layout, "knob right")

    def check(self, shortcut, layout, where):
        try:
            return parse(shortcut, layout)
        except ValueError as problem:
            raise ValueError("%s, %s: %s" % (self.name, where, problem))


class Settings:
    """Profile and light level, kept when the macropad is unplugged."""

    def __init__(self, light, profiles):
        stored = microcontroller.nvm[0:3]
        if stored[0] == MARK and stored[2] <= 100:
            self.profile = stored[1] % profiles
            self.light = stored[2]
        else:
            self.profile = 0
            self.light = max(0, min(100, light))
        self.save_at = None

    def changed(self, now):
        self.save_at = now + SAVE_AFTER

    def update(self, now):
        if self.save_at is not None and now >= self.save_at:
            self.save_at = None
            values = bytes((MARK, self.profile, self.light))
            if microcontroller.nvm[0:3] != values:
                microcontroller.nvm[0:3] = values


class Macropad:
    def __init__(self):
        self.screen = Screen(config.SCREEN, config.SCREEN_UPSIDE_DOWN)
        try:
            self.profiles = [
                Profile(entry, index + 1, config.LAYOUT) for index, entry in enumerate(config.PROFILES)
            ]
            if not self.profiles:
                raise ValueError("PROFILES is empty")
        except ValueError as problem:
            self.stop(str(problem))
        self.settings = Settings(config.LIGHT, len(self.profiles))
        self.computer = Computer(config.LAYOUT)
        self.lights = Lights(self.settings.light)
        self.keys = keypad.Keys(
            pins.KEYS + (pins.KNOB_PUSH,), value_when_pressed=False, pull=True,
            interval=0.005, debounce_threshold=2)
        first, second = pins.KNOB_A, pins.KNOB_B
        if config.KNOB_REVERSED:
            first, second = second, first
        self.knob = rotaryio.IncrementalEncoder(first, second, config.KNOB_STEPS)
        self.position = self.knob.position
        self.running = {}               # action started by each key that is down
        self.pushed_at = None           # when the knob was pushed, None when it is up
        self.setting_until = None       # end of the light setting, None when it is closed
        self.used_at = now_ms()
        self.asleep = False
        self.show_profile()
        gc.collect()

    @property
    def profile(self):
        return self.profiles[self.settings.profile]

    def stop(self, message):
        """Show what is wrong in config.py and wait: saving the file restarts the program."""
        print("config.py:", message)
        self.screen.show_error(message)
        self.screen.update()
        self.screen.light(100)
        while True:
            time.sleep(1)

    def show_profile(self):
        self.screen.show_profile(self.settings.profile, self.profile)
        self.lights.show(self.profile.colour)

    def change_profile(self, step, now):
        self.settings.profile = (self.settings.profile + step) % len(self.profiles)
        self.settings.changed(now)
        self.show_profile()

    # ---- keys and knob ---------------------------------------------------
    def key_down(self, key, now):
        action = self.profile.actions[key]
        self.running[key] = action
        self.computer.press(action)
        self.screen.press(key, True)
        self.lights.press(key)
        if action[0] == "profile":
            self.change_profile(action[1], now)

    def key_up(self, key):
        action = self.running.pop(key, None)
        if action is not None:
            self.computer.release(action)
        self.screen.press(key, False)

    def knob_push(self, down, now):
        if down:
            self.pushed_at = now
            return
        if self.pushed_at is None:
            return                      # this push has already opened the light setting
        self.pushed_at = None
        if self.setting_until is not None:
            self.close_setting()
        else:
            self.change_profile(1, now)

    def knob_turn(self, steps, now):
        self.lights.turn(steps)
        if self.setting_until is not None:
            level = max(0, min(100, self.settings.light + 5 * steps))
            self.settings.light = level
            self.settings.changed(now)
            self.lights.level = level
            self.setting_until = now + SETTING_TIME
            self.screen.show_level("LED %d" % level, level)
            return
        self.screen.turn(steps)
        action = self.profile.right if steps > 0 else self.profile.left
        for _ in range(abs(steps)):
            self.computer.tap(action)

    def open_setting(self, now):
        self.pushed_at = None
        self.setting_until = now + SETTING_TIME
        self.screen.show_level("LED %d" % self.settings.light, self.settings.light)

    def close_setting(self):
        self.setting_until = None
        self.screen.show_knob(self.profile)

    # ---- one round of the program ------------------------------------------
    def step(self, now):
        used = False
        event = self.keys.events.get()
        while event is not None:
            used = True
            if event.key_number == KNOB_KEY:
                self.knob_push(event.pressed, now)
            elif event.pressed:
                self.key_down(event.key_number, now)
            else:
                self.key_up(event.key_number)
            event = self.keys.events.get()

        position = self.knob.position
        if position != self.position:
            used = True
            steps = position - self.position
            self.position = position
            self.knob_turn(steps, now)

        if self.pushed_at is not None and now - self.pushed_at >= HOLD:
            self.open_setting(now)
        if self.setting_until is not None and now >= self.setting_until:
            self.close_setting()

        self.sleep_or_wake(used, now)
        self.screen.show_connected(self.computer.connected)
        self.screen.update()
        self.lights.update(now)
        self.settings.update(now)

    def sleep_or_wake(self, used, now):
        if used or self.running:
            self.used_at = now
        if config.SLEEP_MINUTES > 0:
            self.asleep = now - self.used_at > config.SLEEP_MINUTES * 60000
        self.lights.asleep = self.asleep
        if self.asleep:
            self.screen.light(self.screen.lit - 1)
        elif self.screen.lit < 100:
            self.screen.light(self.screen.lit + 4)


def now_ms():
    return time.monotonic_ns() // 1000000


def run():
    macropad = Macropad()
    while True:
        macropad.step(now_ms())
        time.sleep(0.002)
