# SPDX-License-Identifier: MIT
"""Starts again by itself after a dip of the USB voltage, instead of waiting in safe mode."""

import microcontroller
import supervisor

if supervisor.runtime.safe_mode_reason == supervisor.SafeModeReason.BROWNOUT:
    microcontroller.reset()
