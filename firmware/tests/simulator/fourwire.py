"""Stand-in for the display connection."""


class FourWire:
    def __init__(self, spi_bus, *, command=None, chip_select=None, reset=None, baudrate=24000000):
        self.pins = {"command": command, "chip_select": chip_select, "reset": reset}
        self.baudrate = baudrate
