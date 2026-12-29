# SPDX-License-Identifier: MIT
"""Turns the words of config.py, such as "CTRL+SHIFT+S", into key codes.

An action is a tuple whose first item says what to do:
("keys", codes)  ("media", code)  ("wheel", amount, codes)  ("mouse", button)
("text", string)  ("profile", step)  ("wait", seconds)  ("list", actions)  ("none",)
"""

CTRL = 0xE0
SHIFT = 0xE1
ALT = 0xE2
WIN = 0xE3
ALTGR = 0xE6

NAMES = {
    "CTRL": CTRL,
    "SHIFT": SHIFT,
    "ALT": ALT,
    "ALTGR": ALTGR,
    "WIN": WIN,
    "CMD": WIN,
    "ENTER": 0x28,
    "ESC": 0x29,
    "BACKSPACE": 0x2A,
    "TAB": 0x2B,
    "SPACE": 0x2C,
    "CAPSLOCK": 0x39,
    "PRINTSCREEN": 0x46,
    "PAUSE": 0x48,
    "INSERT": 0x49,
    "HOME": 0x4A,
    "PAGEUP": 0x4B,
    "DELETE": 0x4C,
    "END": 0x4D,
    "PAGEDOWN": 0x4E,
    "RIGHT": 0x4F,
    "LEFT": 0x50,
    "DOWN": 0x51,
    "UP": 0x52,
    "NUM/": 0x54,
    "NUM*": 0x55,
    "NUM-": 0x56,
    "NUM+": 0x57,
    "NUMENTER": 0x58,
    "NUM0": 0x62,
    "NUM.": 0x63,
}
for _number in range(1, 10):
    NAMES["NUM%d" % _number] = 0x58 + _number
for _number in range(1, 13):
    NAMES["F%d" % _number] = 0x39 + _number
    NAMES["F%d" % (_number + 12)] = 0x67 + _number

MEDIA = {
    "VOL+": 0xE9,
    "VOL-": 0xEA,
    "MUTE": 0xE2,
    "PLAY": 0xCD,
    "NEXT": 0xB5,
    "PREV": 0xB6,
    "STOP": 0xB7,
}
MOUSE = {"CLICK": 1, "RIGHT CLICK": 2, "MIDDLE CLICK": 4}

# Where each sign is on the keyboard: (key code, keys held with it).
LAYOUTS = {
    "us": {
        "!": (0x1E, SHIFT), "@": (0x1F, SHIFT), "#": (0x20, SHIFT), "$": (0x21, SHIFT),
        "%": (0x22, SHIFT), "^": (0x23, SHIFT), "&": (0x24, SHIFT), "*": (0x25, SHIFT),
        "(": (0x26, SHIFT), ")": (0x27, SHIFT), "-": (0x2D,), "_": (0x2D, SHIFT),
        "=": (0x2E,), "+": (0x2E, SHIFT), "[": (0x2F,), "{": (0x2F, SHIFT),
        "]": (0x30,), "}": (0x30, SHIFT), "\\": (0x31,), "|": (0x31, SHIFT),
        ";": (0x33,), ":": (0x33, SHIFT), "'": (0x34,), '"': (0x34, SHIFT),
        "`": (0x35,), "~": (0x35, SHIFT), ",": (0x36,), "<": (0x36, SHIFT),
        ".": (0x37,), ">": (0x37, SHIFT), "/": (0x38,), "?": (0x38, SHIFT),
    },
    "it": {
        "\\": (0x35,), "|": (0x35, SHIFT), "!": (0x1E, SHIFT), '"': (0x1F, SHIFT),
        "£": (0x20, SHIFT), "$": (0x21, SHIFT), "%": (0x22, SHIFT), "&": (0x23, SHIFT),
        "/": (0x24, SHIFT), "(": (0x25, SHIFT), ")": (0x26, SHIFT), "=": (0x27, SHIFT),
        "'": (0x2D,), "?": (0x2D, SHIFT), "ì": (0x2E,), "^": (0x2E, SHIFT),
        "è": (0x2F,), "é": (0x2F, SHIFT), "[": (0x2F, ALTGR), "{": (0x2F, ALTGR, SHIFT),
        "+": (0x30,), "*": (0x30, SHIFT), "]": (0x30, ALTGR), "}": (0x30, ALTGR, SHIFT),
        "ò": (0x33,), "ç": (0x33, SHIFT), "@": (0x33, ALTGR), "à": (0x34,),
        "°": (0x34, SHIFT), "#": (0x34, ALTGR), "ù": (0x31,), "§": (0x31, SHIFT),
        ",": (0x36,), ";": (0x36, SHIFT), ".": (0x37,), ":": (0x37, SHIFT),
        "-": (0x38,), "_": (0x38, SHIFT), "<": (0x64,), ">": (0x64, SHIFT),
        "€": (0x08, ALTGR),
    },
}
ACCENTS = {"À": "à", "È": "è", "É": "é", "Ì": "ì", "Ò": "ò", "Ù": "ù"}


def codes_for(sign, layout):
    """Key codes that type one sign; an empty tuple when the layout does not have it."""
    if "a" <= sign <= "z":
        return (0x04 + ord(sign) - ord("a"),)
    if "A" <= sign <= "Z":
        return (0x04 + ord(sign) - ord("A"), SHIFT)
    if "1" <= sign <= "9":
        return (0x1E + ord(sign) - ord("1"),)
    if sign == "0":
        return (0x27,)
    if sign == " ":
        return (NAMES["SPACE"],)
    if sign == "\n":
        return (NAMES["ENTER"],)
    return LAYOUTS[layout].get(ACCENTS.get(sign, sign), ())


def split(text):
    """Split at each plus sign, except one that is a key itself, as in "CTRL++" or "NUM+"."""
    parts = []
    word = ""
    for index, sign in enumerate(text):
        if sign == "+" and word and index < len(text) - 1:
            parts.append(word)
            word = ""
        else:
            word += sign
    parts.append(word)
    return parts


def parse(shortcut, layout):
    """Action for one entry of config.py. Raises ValueError with a sentence for the display."""
    if layout not in LAYOUTS:
        raise ValueError('LAYOUT "%s": use "it" or "us"' % layout)
    if isinstance(shortcut, (list, tuple)):
        return ("list", tuple(parse(item, layout) for item in shortcut))
    if not isinstance(shortcut, str) or not shortcut:
        raise ValueError('a shortcut is a text such as "CTRL+S"')

    if shortcut.upper().startswith("TEXT:"):
        text = shortcut[5:]
        for sign in text:
            if not codes_for(sign, layout):
                raise ValueError('cannot type "%s" with this layout' % sign)
        return ("text", text)

    words = shortcut.upper().strip()
    if words in ("NONE", "PROFILE+", "PROFILE-"):
        return ("none",) if words == "NONE" else ("profile", 1 if words == "PROFILE+" else -1)
    if words in MEDIA:
        return ("media", MEDIA[words])
    if words in MOUSE:
        return ("mouse", MOUSE[words])
    if words.startswith("WAIT:"):
        try:
            return ("wait", float(words[5:]))
        except ValueError:
            raise ValueError('"%s": write for example WAIT:0.2' % shortcut)

    codes = []
    wheel = 0
    for part in split(words):
        part = part.strip()
        if part in ("WHEEL+", "WHEEL-"):
            wheel = 1 if part == "WHEEL+" else -1
        elif part in NAMES:
            codes.append(NAMES[part])
        elif len(part) == 1 and codes_for(part, layout):
            found = codes_for(part, layout)
            # "S" in a shortcut is the key, not a capital letter.
            codes += found[:1] if "A" <= part <= "Z" else found
        else:
            raise ValueError('"%s": I do not know "%s"' % (shortcut, part))
    if wheel:
        return ("wheel", wheel, tuple(codes))
    return ("keys", tuple(codes))
