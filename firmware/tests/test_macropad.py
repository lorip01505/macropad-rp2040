"""Runs the whole program on the simulated board and looks at what comes out."""

import pytest

CTRL = 0x01
SHIFT = 0x02


def keyboard(*codes, modifiers=0):
    codes = tuple(codes) + (0,) * (6 - len(codes))
    return ("keyboard", bytes((modifiers, 0) + codes))


def test_first_picture(bench):
    assert bench.display.rotation == 270
    assert bench.display.refreshes >= 1
    assert len(bench.display.picture.getcolors(100000)) >= 5
    assert bench.macropad.screen.backlight.duty_cycle == 65535 * 80 // 100


def test_key_goes_down_and_up(bench):
    bench.press(5)                                  # SALVA: CTRL+S
    assert bench.sent() == [keyboard(0x16, modifiers=CTRL)]
    bench.wait(2000)
    assert bench.sent() == []                       # held: nothing more is sent
    bench.release(5)
    assert bench.sent() == [keyboard()]


def test_two_keys_share_ctrl(bench):
    bench.press(4)                                  # CTRL+Z
    bench.press(5)                                  # CTRL+S
    bench.sent()
    bench.release(4)
    assert bench.sent() == [keyboard(0x16, modifiers=CTRL)]
    bench.release(5)
    assert bench.sent() == [keyboard()]


def test_knob_zooms(bench):
    bench.turn(1)                                   # SHIFT+Z
    assert bench.sent() == [keyboard(0x1D, modifiers=SHIFT), keyboard()]
    bench.turn(-2)                                  # Z, twice
    assert bench.sent() == [keyboard(0x1D), keyboard()] * 2


def test_knob_push_changes_profile_and_is_remembered(bench, app, board):
    names = [profile.name for profile in bench.macropad.profiles]
    bench.press(6)
    bench.release(6)
    assert bench.macropad.profile.name == names[1]
    assert board.nvm[0] == 0xFF                     # not written at once
    bench.wait(6000)
    assert board.nvm[0:3] == bytes((0x5A, 1, 70))
    again = type(bench)(app)
    assert again.macropad.profile.name == names[1]


def test_profiles_go_round(bench):
    count = len(bench.macropad.profiles)
    for _ in range(count):
        bench.press(6)
        bench.release(6)
    assert bench.macropad.settings.profile == 0


def test_media_profile(bench):
    for _ in range(2):
        bench.press(6)
        bench.release(6)
    bench.sent()
    bench.turn(1)
    assert bench.sent() == [("media", b"\xe9\x00"), ("media", b"\x00\x00")]
    bench.press(1)
    assert bench.sent() == [("media", b"\xcd\x00")]
    bench.release(1)
    assert bench.sent() == [("media", b"\x00\x00")]


def test_mouse_wheel(bench):
    bench.press(6)
    bench.release(6)
    bench.sent()
    bench.turn(1)
    kinds = [name for name, report in bench.sent()]
    assert kinds == ["mouse"]


def test_long_push_sets_the_lights(bench, board):
    before = bench.macropad.settings.profile
    bench.press(6)
    bench.wait(700)
    bench.release(6)
    bench.turn(4)
    assert bench.macropad.settings.light == 90
    assert bench.sent() == []                       # the computer does not see it
    assert bench.macropad.settings.profile == before
    bench.turn(100)
    assert bench.macropad.settings.light == 100
    bench.turn(-100)
    assert bench.macropad.settings.light == 0
    bench.turn(3)
    bench.wait(6000)                                # closes by itself and is stored
    assert bench.macropad.setting_until is None
    assert board.nvm[2] == 15
    bench.turn(1)
    assert bench.sent() != []


def test_lights_follow_the_keys(bench):
    bench.wait(2000)
    calm = list(bench.lights.shown)
    assert all(0 < sum(colour) for colour in calm)
    bench.press(3)                                  # front left
    bench.wait(30)
    flash = [sum(colour) - sum(before) for colour, before in zip(bench.lights.shown, calm)]
    assert flash.index(max(flash)) in (1, 2)
    bench.release(3)


def test_lights_stay_within_the_usb_budget(bench):
    bench.macropad.settings.light = 100
    bench.macropad.lights.level = 100
    for key in range(6):
        bench.press(key)
    bench.wait(100)
    # 5 mA for each colour of each light at full strength.
    milliamps = sum(sum(colour) for colour in bench.lights.shown) / 255 * 5
    assert milliamps <= 90


def test_sleep_and_wake(bench):
    bench.wait(11 * 60000, step=50)
    assert bench.macropad.screen.backlight.duty_cycle == 0
    assert all(colour == (0, 0, 0) for colour in bench.lights.shown)
    bench.press(1)                                  # wakes and works at the same time
    assert bench.sent() == [keyboard(0x09)]
    bench.release(1)
    bench.wait(1000)
    assert bench.macropad.screen.backlight.duty_cycle > 0


def test_works_without_a_computer(bench):
    import supervisor

    supervisor.runtime.usb_connected = False
    bench.press(5)
    bench.turn(3)
    bench.release(5)
    assert bench.sent() == []
    supervisor.runtime.usb_connected = True
    bench.press(5)
    assert bench.sent() == [keyboard(0x16, modifiers=CTRL)]


def test_mistake_in_config_is_shown(board, app, monkeypatch):
    import busdisplay

    broken = [dict(app.config.PROFILES[0])]
    broken[0]["keys"] = [("SALVA", "CTLR+S")] + list(broken[0]["keys"][1:])
    monkeypatch.setattr(app.config, "PROFILES", broken)

    class Stop(Exception):
        pass

    def sleep(seconds):
        raise Stop

    monkeypatch.setattr(app.time, "sleep", sleep)
    with pytest.raises(Stop):
        app.Macropad()
    assert busdisplay.last.refreshes == 1
    assert len(busdisplay.last.picture.getcolors(1000)) >= 3


@pytest.mark.parametrize("name", ["title", "key", "small"])
def test_fonts_have_every_sign_of_the_keyboard(name, app):
    from adafruit_bitmap_font import bitmap_font

    font = bitmap_font.load_font("fonts/%s.pcf" % name)
    signs = "".join(chr(code) for code in range(32, 127)) + "ÀÈÉÌÒÙàèéìòù€"
    font.load_glyphs(signs)
    assert [sign for sign in signs if font.get_glyph(ord(sign)) is None] == []
