"""The words of config.py must become the right key codes."""

import importlib.util
from pathlib import Path

import pytest
from macropad.shortcuts import ALT, ALTGR, CTRL, LAYOUTS, SHIFT, WIN, codes_for, parse, split


@pytest.mark.parametrize("text, parts", [
    ("CTRL+S", ["CTRL", "S"]),
    ("CTRL++", ["CTRL", "+"]),
    ("+", ["+"]),
    ("NUM+", ["NUM+"]),
    ("CTRL+NUM+", ["CTRL", "NUM+"]),
    ("CTRL+SHIFT+F5", ["CTRL", "SHIFT", "F5"]),
])
def test_split(text, parts):
    assert split(text) == parts


@pytest.mark.parametrize("text, layout, action", [
    ("CTRL+S", "us", ("keys", (CTRL, 0x16))),
    ("ctrl+shift+z", "us", ("keys", (CTRL, SHIFT, 0x1D))),
    ("SHIFT+ALT+F", "it", ("keys", (SHIFT, ALT, 0x09))),
    ("WIN+D", "us", ("keys", (WIN, 0x07))),
    ("F5", "us", ("keys", (0x3E,))),
    ("F12", "us", ("keys", (0x45,))),
    ("F13", "us", ("keys", (0x68,))),
    ("F24", "us", ("keys", (0x73,))),
    ("END", "us", ("keys", (0x4D,))),
    ("CTRL+8", "it", ("keys", (CTRL, 0x25))),
    ("CTRL+0", "it", ("keys", (CTRL, 0x27))),
    ("NUM1", "us", ("keys", (0x59,))),
    ("NUM9", "us", ("keys", (0x61,))),
    ("NUM0", "us", ("keys", (0x62,))),
    ("CTRL++", "it", ("keys", (CTRL, 0x30))),
    ("CTRL++", "us", ("keys", (CTRL, 0x2E, SHIFT))),
    ("CTRL+-", "it", ("keys", (CTRL, 0x38))),
    ("CTRL+/", "us", ("keys", (CTRL, 0x38))),
    ("CTRL+Ù", "it", ("keys", (CTRL, 0x31))),
    ("CTRL+ò", "it", ("keys", (CTRL, 0x33))),
    ("VOL+", "us", ("media", 0xE9)),
    ("PLAY", "us", ("media", 0xCD)),
    ("WHEEL+", "us", ("wheel", 1, ())),
    ("CTRL+WHEEL-", "us", ("wheel", -1, (CTRL,))),
    ("RIGHT CLICK", "us", ("mouse", 2)),
    ("PROFILE-", "us", ("profile", -1)),
    ("WAIT:0.2", "us", ("wait", 0.2)),
    ("NONE", "us", ("none",)),
    ("TEXT:Ciao!", "it", ("text", "Ciao!")),
    (["CTRL+K", "S"], "us", ("list", (("keys", (CTRL, 0x0E)), ("keys", (0x16,))))),
])
def test_parse(text, layout, action):
    assert parse(text, layout) == action


@pytest.mark.parametrize("text, words", [
    ("CTLR+S", "CTLR"),
    ("CTRL+", "CTRL+"),
    ("WAIT:x", "WAIT"),
    ("TEXT:日", "日"),
    ("", "shortcut"),
    (None, "shortcut"),
])
def test_mistakes_are_explained(text, words):
    with pytest.raises(ValueError) as problem:
        parse(text, "it")
    assert words in str(problem.value)


def test_unknown_layout():
    with pytest.raises(ValueError):
        parse("CTRL+S", "fr")


def test_signs_of_the_italian_keyboard():
    assert codes_for("@", "it") == (0x33, ALTGR)
    assert codes_for("#", "it") == (0x34, ALTGR)
    assert codes_for("{", "it") == (0x2F, ALTGR, SHIFT)
    assert codes_for("/", "it") == (0x24, SHIFT)
    assert codes_for("è", "it") == (0x2F,)
    assert codes_for("È", "it") == (0x2F,)
    assert codes_for("A", "it") == (0x04, SHIFT)


def test_every_ascii_sign_can_be_typed():
    missing = {"us": "", "it": "`~"}       # the Italian keyboard has no key for these two
    for layout in LAYOUTS:
        for code in range(33, 127):
            sign = chr(code)
            assert bool(codes_for(sign, layout)) == (sign not in missing[layout]), (layout, sign)


def test_no_sign_shares_its_keys_with_another():
    for layout, signs in LAYOUTS.items():
        places = [tuple(sorted(codes)) for codes in signs.values()]
        assert len(places) == len(set(places)), layout


@pytest.mark.parametrize("path", [
    "CIRCUITPY/config.py", "examples/config_us.py",
])
def test_configurations_are_valid(path, app):
    source = Path(__file__).resolve().parent.parent / path
    spec = importlib.util.spec_from_file_location("checked_config", source)
    config = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config)
    for number, entry in enumerate(config.PROFILES):
        profile = app.Profile(entry, number + 1, config.LAYOUT)
        assert len(profile.actions) == 6
        assert 0 <= profile.colour <= 0xFFFFFF
