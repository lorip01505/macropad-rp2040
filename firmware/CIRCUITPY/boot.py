# SPDX-License-Identifier: MIT
"""Runs once when the macropad gets power: how it presents itself to the computer."""

import supervisor
import usb_hid
import usb_midi

supervisor.set_usb_identification("Lorenzo Pirini", "Macropad RP2040")
usb_midi.disable()
usb_hid.enable((usb_hid.Device.KEYBOARD, usb_hid.Device.MOUSE, usb_hid.Device.CONSUMER_CONTROL))
