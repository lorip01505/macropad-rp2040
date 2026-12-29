"""Stand-in for the font types."""

from collections import namedtuple

FontProtocol = object
Glyph = namedtuple("Glyph", ("bitmap", "tile_index", "width", "height", "dx", "dy", "shift_x", "shift_y"))
