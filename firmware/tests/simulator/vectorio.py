"""Stand-in for the rectangles with round corners of CircuitPython 11."""


class Rectangle:
    def __init__(self, *, pixel_shader, width, height, x=0, y=0, color_index=0, radius=0):
        assert radius <= min(width, height) // 2, "radius larger than half the short side"
        self.pixel_shader = pixel_shader
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.color_index = color_index
        self.radius = radius
        self.hidden = False

    def covers(self, column, row):
        radius = self.radius
        across = max(radius - column - 0.5, column + 0.5 - (self.width - radius), 0)
        down = max(radius - row - 0.5, row + 0.5 - (self.height - radius), 0)
        return across * across + down * down <= radius * radius

    def paint(self, put, x, y, scale):
        assert self.width >= 1 and self.height >= 1
        colour = self.pixel_shader[self.color_index]
        for row in range(self.height):
            for column in range(self.width):
                if self.radius == 0 or self.covers(column, row):
                    put(x + (self.x + column) * scale, y + (self.y + row) * scale, scale, colour)
