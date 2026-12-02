# ==============================================================================
# code.py — Firmware CircuitPython + KMK per Mini Macro-Pad RP2040 (v1.1 Color IPS)
# Hardware: PCB v1.1 (70x74 mm) · 6 tasti MX + EC11 + IPS 1.14" ST7789 + SK6812 + Qwiic
# ==============================================================================
# Mappa pin verificata sullo schema KiCad (hardware/macropad-rp2040.kicad_sch):
#   - Matrice 2x3 (COL2ROW): COL = GP14, GP15, GP16 | ROW = GP12, GP13
#   - Encoder EC11:          A = GP2, B = GP3, Clic = GP4
#   - IPS 1.14" 240x135 SPI: SCK = GP10, MOSI = GP11, RES = GP8, DC = GP9,
#                            CS = GP7, BLK = GP5 (hardware SPI1)
#   - LED RGB SK6812MINI-E:  DIN = GP6 (1 LED)
#   - Porta Qwiic (I2C1):    SDA = GP18, SCL = GP19 (espansioni future)
# ==============================================================================

import board
import busio
import digitalio
import neopixel

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys

# --- 1. Inizializzazione tastiera e matrice 2x3 ---
keyboard = KMKKeyboard()
keyboard.col_pins = (board.GP14, board.GP15, board.GP16)
keyboard.row_pins = (board.GP12, board.GP13)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# --- 2. Profili, colori RGB (SK6812 su GP6) ed etichette schermo IPS ---
PROFILES = [
    {
        "title": "01 SIEMENS NX",
        "knob":  "KNOB: ZOOM +/-  |  CLIC: PROFILO",
        "rgb":   (159, 232, 112),  # Lime #9FE870
        "bg":    0x163300,         # Forest Ink
        "acc":   0x9FE870,         # Lime
        "keys":  ("FIT", "WIRE", "UNDO", "SKETCH", "EXTRUD", "SAVE"),
    },
    {
        "title": "02 MEDIA & OS",
        "knob":  "KNOB: VOL +/-   |  CLIC: PROFILO",
        "rgb":   (255, 165, 0),    # Ambra
        "bg":    0x1A1A1A,
        "acc":   0xFFAA00,
        "keys":  ("PREV", "PLAY", "NEXT", "MUTE", "COPY", "PASTE"),
    },
    {
        "title": "03 CODING",
        "knob":  "KNOB: SCROLL    |  CLIC: PROFILO",
        "rgb":   (0, 210, 255),    # Ciano
        "bg":    0x0B253A,
        "acc":   0x00D8FF,
        "keys":  ("COMMNT", "FORMAT", "UNDO", "TERM", "SAVE", "RUN F5"),
    },
]

pixel = neopixel.NeoPixel(board.GP6, 1, brightness=0.25, auto_write=True)
pixel[0] = PROFILES[0]["rgb"]

# --- 3. Schermo IPS a colori 1.14" (240x135, ST7789 su SPI1) ---
tft_ready = False
lbl_title = None
lbl_knob = None
lbl_keys = []
bg_palette = None
bar_palette = None

try:
    import displayio
    import terminalio
    from adafruit_display_text import label
    from adafruit_st7789 import ST7789

    # CircuitPython 9+ usa il modulo "fourwire"; le versioni 8 e precedenti
    # avevano FourWire dentro "displayio". Proviamo prima il nuovo nome.
    try:
        from fourwire import FourWire
    except ImportError:
        from displayio import FourWire

    displayio.release_displays()

    # Accende la retroilluminazione (BLK su GP5)
    blk = digitalio.DigitalInOut(board.GP5)
    blk.direction = digitalio.Direction.OUTPUT
    blk.value = True

    spi = busio.SPI(clock=board.GP10, MOSI=board.GP11)
    display_bus = FourWire(
        spi,
        command=board.GP9,
        chip_select=board.GP7,
        reset=board.GP8,
        baudrate=24000000,
    )
    # Schermo IPS 1.14" 240x135 orizzontale (offset standard ST7789 1.14")
    display = ST7789(
        display_bus,
        width=240,
        height=135,
        rowstart=40,
        colstart=53,
        rotation=270,
    )

    root = displayio.Group()

    # Sfondo intero 240x135
    bg_bmp = displayio.Bitmap(240, 135, 1)
    bg_palette = displayio.Palette(1)
    bg_palette[0] = PROFILES[0]["bg"]
    root.append(displayio.TileGrid(bg_bmp, pixel_shader=bg_palette))

    # Barra superiore titolo (240x30 px)
    bar_bmp = displayio.Bitmap(240, 30, 1)
    bar_palette = displayio.Palette(1)
    bar_palette[0] = PROFILES[0]["acc"]
    root.append(displayio.TileGrid(bar_bmp, pixel_shader=bar_palette, x=0, y=0))

    lbl_title = label.Label(terminalio.FONT, text=PROFILES[0]["title"], color=0x0E0F0C, scale=2, x=8, y=15)
    root.append(lbl_title)

    # Griglia 2x3 live dei 6 tasti (righe a y=54 e y=86)
    xs = (14, 92, 170)
    ys = (54, 86)
    for i in range(6):
        r_idx = i // 3
        c_idx = i % 3
        kl = label.Label(
            terminalio.FONT,
            text=PROFILES[0]["keys"][i],
            color=0xFFFFFF,
            scale=1,
            x=xs[c_idx],
            y=ys[r_idx],
        )
        lbl_keys.append(kl)
        root.append(kl)

    # Barra inferiore stato manopola
    lbl_knob = label.Label(terminalio.FONT, text=PROFILES[0]["knob"], color=PROFILES[0]["acc"], scale=1, x=8, y=122)
    root.append(lbl_knob)

    display.root_group = root
    tft_ready = True
except Exception as err:
    print("IPS ST7789 non rilevato (modalita' senza schermo):", err)


def update_ui(layer_idx):
    p = PROFILES[layer_idx % len(PROFILES)]
    pixel[0] = p["rgb"]
    if tft_ready:
        bg_palette[0] = p["bg"]
        bar_palette[0] = p["acc"]
        lbl_title.text = p["title"]
        lbl_knob.text = p["knob"]
        lbl_knob.color = p["acc"]
        for i, kl in enumerate(lbl_keys):
            kl.text = p["keys"][i]


# Modulo Layers che aggiorna insieme LED RGB + schermata IPS a colori!
class ColorStatusLayers(Layers):
    def activate_layer(self, keyboard, layer, idx=None):
        super().activate_layer(keyboard, layer, idx)
        update_ui(layer)


keyboard.modules.append(ColorStatusLayers())
keyboard.extensions.append(MediaKeys())

# --- 4. Manopola rotativa EC11 + clic (GP2, GP3, GP4) ---
encoder_handler = EncoderHandler()
encoder_handler.pins = ((board.GP2, board.GP3, board.GP4, False),)
keyboard.modules.append(encoder_handler)

# --- 5. Porta di espansione Qwiic / STEMMA QT su I2C1 (GP18/GP19) ---
# i2c_qwiic = busio.I2C(scl=board.GP19, sda=board.GP18)

# --- 6. Scorciatoie dei 6 tasti per i 3 profili ---
# ATTENZIONE LAYOUT TASTIERA: i codici KC.* indicano la POSIZIONE FISICA del
# tasto su una tastiera americana (layout US). Se il PC usa il layout ITALIANO,
# alcuni simboli cambiano:
#   KC.SLSH -> tasto "-"    KC.GRV  -> tasto "\"
#   KC.EQL  -> tasto "i accentata"   KC.MINS -> tasto "'" (apostrofo)
# Lettere, numeri, F1-F12 e Ctrl/Shift/Alt restano uguali.
# Prova ogni scorciatoia sul tuo PC e, se serve, cambia il codice KC.* qui sotto.
FIT_VIEW = KC.LCTL(KC.F)
UNDO     = KC.LCTL(KC.Z)
SAVE     = KC.LCTL(KC.S)
COPY     = KC.LCTL(KC.C)
PASTE    = KC.LCTL(KC.V)
COMMENT  = KC.LCTL(KC.SLSH)
FORMAT   = KC.LSFT(KC.LALT(KC.F))
TERMINAL = KC.LCTL(KC.GRV)

keyboard.keymap = [
    [FIT_VIEW, KC.W,    UNDO,  KC.S,     KC.X, SAVE],   # 0: Siemens NX
    [KC.MPRV,  KC.MPLY, KC.MNXT, KC.MUTE, COPY, PASTE], # 1: Media & OS
    [COMMENT,  FORMAT,  UNDO,  TERMINAL, SAVE, KC.F5],  # 2: Coding
]

encoder_handler.map = [
    ((KC.LCTL(KC.EQL), KC.LCTL(KC.MINS), KC.TO(1)),),
    ((KC.VOLU,         KC.VOLD,          KC.TO(2)),),
    ((KC.PGUP,         KC.PGDN,          KC.TO(0)),),
]

if __name__ == "__main__":
    keyboard.go()
