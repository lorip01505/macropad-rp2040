# SPDX-License-Identifier: MIT
"""Everything you may want to change is in this file.

Save it on the CIRCUITPY drive and the macropad restarts with the new settings.
A typing mistake does no harm: the display says which key to fix.

How to write a shortcut:

    "CTRL+SHIFT+S"          keys pressed together
    ["CTRL+K", "CTRL+C"]    one after the other
    "TEXT:hello"            types the text
    "VOL+" "VOL-" "MUTE" "PLAY" "NEXT" "PREV"
    "WHEEL+" "WHEEL-"       mouse wheel; "CTRL+WHEEL+" works too
    "CLICK" "RIGHT CLICK" "MIDDLE CLICK"
    "PROFILE+" "PROFILE-"   next or previous profile
    "WAIT:0.2"              a pause in seconds, inside a list
    "NONE"                  nothing

Other key names: ENTER ESC TAB SPACE BACKSPACE DELETE INSERT HOME END PAGEUP PAGEDOWN
UP DOWN LEFT RIGHT PRINTSCREEN F1 to F24 ALT ALTGR WIN NUM0 to NUM9 NUM+ NUM- NUM* NUM/
"""

LAYOUT = "it"               # keyboard layout set on the computer: "it" or "us"
LIGHT = 70                  # lights at the first start, 0 to 100; then hold the knob to change them
SCREEN = 80                 # display brightness, 1 to 100
SLEEP_MINUTES = 10          # minutes without use before display and lights go off; 0 = never
SCREEN_UPSIDE_DOWN = False  # True if the picture is upside down
KNOB_REVERSED = False       # True if left and right are swapped
KNOB_STEPS = 4              # 2 if the knob needs two clicks for one step

# Each profile has six keys: three in the back row, three in the front row, left to right.
# A key is ("label on the display", shortcut). The knob is ("label", turned left, turned right).
PROFILES = [
    {
        "name": "SOLIDWORKS",
        "colour": 0x9FE870,
        "keys": [
            ("NORMALE", "CTRL+8"),
            ("ADATTA", "F"),
            ("ISO", "CTRL+7"),
            ("MENU S", "S"),
            ("ANNULLA", "CTRL+Z"),
            ("SALVA", "CTRL+S"),
        ],
        "knob": ("ZOOM", "Z", "SHIFT+Z"),
    },
    {
        "name": "SIEMENS NX",
        "colour": 0x4FD1C5,
        "keys": [
            ("SCHIZZO", "S"),
            ("ESTRUDI", "X"),
            ("ADATTA", "CTRL+F"),
            ("ISO", "END"),
            ("ANNULLA", "CTRL+Z"),
            ("SALVA", "CTRL+S"),
        ],
        "knob": ("ZOOM", "WHEEL-", "WHEEL+"),
    },
    {
        "name": "MEDIA",
        "colour": 0xFFB347,
        "keys": [
            ("PREC", "PREV"),
            ("PLAY", "PLAY"),
            ("SUCC", "NEXT"),
            ("MUTO", "MUTE"),
            ("COPIA", "CTRL+C"),
            ("INCOLLA", "CTRL+V"),
        ],
        "knob": ("VOLUME", "VOL-", "VOL+"),
    },
    {
        "name": "VS CODE",
        "colour": 0x5AA9FF,
        "keys": [
            ("COMMENTA", "CTRL+Ù"),
            ("FORMATTA", "SHIFT+ALT+F"),
            ("CERCA", "CTRL+SHIFT+F"),
            ("TERMINALE", "CTRL+Ò"),
            ("SALVA", "CTRL+S"),
            ("ESEGUI", "F5"),
        ],
        "knob": ("SCORRI", "WHEEL+", "WHEEL-"),
    },
]
