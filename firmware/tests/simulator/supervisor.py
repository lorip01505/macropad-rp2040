"""Stand-in for the state of CircuitPython."""


class Runtime:
    usb_connected = True
    serial_connected = False
    display = None


runtime = Runtime()


def ticks_ms():
    return 0
