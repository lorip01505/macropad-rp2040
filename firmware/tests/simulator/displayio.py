"""Stand-in for the drawing objects of CircuitPython."""


class Bitmap:
    def __init__(self, width, height, value_count):
        self.width = width
        self.height = height
        self.values = [0] * (width * height)
        self.value_count = value_count

    def place(self, key):
        return key[1] * self.width + key[0] if isinstance(key, tuple) else key

    def __getitem__(self, key):
        return self.values[self.place(key)]

    def __setitem__(self, key, value):
        assert 0 <= value < self.value_count
        self.values[self.place(key)] = value

    def fill(self, value):
        self.values = [value] * len(self.values)


class Palette:
    def __init__(self, count):
        self.colours = [0] * count
        self.clear = [False] * count

    def __len__(self):
        return len(self.colours)

    def __getitem__(self, index):
        return self.colours[index]

    def __setitem__(self, index, colour):
        self.colours[index] = colour

    def make_transparent(self, index):
        self.clear[index] = True

    def make_opaque(self, index):
        self.clear[index] = False

    def is_transparent(self, index):
        return self.clear[index]


class TileGrid:
    def __init__(self, bitmap, *, pixel_shader, width=1, height=1, tile_width=None, tile_height=None,
                 default_tile=0, x=0, y=0):
        self.bitmap = bitmap
        self.pixel_shader = pixel_shader
        self.x = x
        self.y = y
        self.hidden = False

    def paint(self, put, x, y, scale):
        for row in range(self.bitmap.height):
            for column in range(self.bitmap.width):
                index = self.bitmap[column, row]
                if not self.pixel_shader.clear[index]:
                    put(x + (self.x + column) * scale, y + (self.y + row) * scale, scale, self.pixel_shader[index])


class Group:
    def __init__(self, *, scale=1, x=0, y=0):
        self.own_scale = scale
        self.x = x
        self.y = y
        self.hidden = False
        self.members = []

    @property
    def scale(self):
        return self.own_scale

    @scale.setter
    def scale(self, value):
        self.own_scale = value

    def append(self, item):
        self.members.append(item)

    def insert(self, index, item):
        self.members.insert(index, item)

    def pop(self, index=-1):
        return self.members.pop(index)

    def remove(self, item):
        self.members.remove(item)

    def index(self, item):
        return self.members.index(item)

    def __len__(self):
        return len(self.members)

    def __getitem__(self, index):
        return self.members[index]

    def __setitem__(self, index, item):
        self.members[index] = item

    def paint(self, put, x, y, scale):
        for item in self.members:
            if not getattr(item, "hidden", False):
                item.paint(put, x + self.x * scale, y + self.y * scale, scale * self.own_scale)
