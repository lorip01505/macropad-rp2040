"""Stand-in for the pins of the board."""


def __getattr__(name):
    if name.startswith("GP") and name[2:].isdigit() and int(name[2:]) <= 28:
        return name
    raise AttributeError(name)
