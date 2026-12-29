# SPDX-License-Identifier: MIT
"""Where everything is wired on the board, revision 2.0 (see hardware/macropad-rp2040.kicad_sch)."""

import board

# Keys, back row then front row, left to right. A pressed key connects its pin to ground.
KEYS = (board.GP11, board.GP7, board.GP3, board.GP10, board.GP8, board.GP4)

KNOB_A = board.GP0
KNOB_B = board.GP1
KNOB_PUSH = board.GP2

LIGHTS = board.GP12

LCD_CLK = board.GP22
LCD_DIN = board.GP23
LCD_CS = board.GP24
LCD_DC = board.GP25
LCD_RST = board.GP26
LCD_BL = board.GP27

# Free I2C port on the left side (Qwiic / STEMMA QT connector).
I2C_SDA = board.GP16
I2C_SCL = board.GP17
