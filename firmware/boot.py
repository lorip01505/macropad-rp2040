# boot.py — Configurazione USB all'avvio del Mini Macro-Pad RP2040
# Mantiene sempre visibile la chiavetta CIRCUITPY così puoi modificare code.py
# dal Blocco Note in qualsiasi momento senza bloccare la scheda.

import usb_hid

# Abilita tastiera standard + controlli multimediali (volume, play/pausa)
usb_hid.enable((
    usb_hid.Device.KEYBOARD,
    usb_hid.Device.CONSUMER_CONTROL,
))
