"""Stand-in for the copy of one picture into another."""


def blit(dest_bitmap, source_bitmap, x, y, *, x1=0, y1=0, x2=None, y2=None, skip_source_index=None,
         skip_dest_index=None):
    x2 = source_bitmap.width if x2 is None else x2
    y2 = source_bitmap.height if y2 is None else y2
    for row in range(y1, y2):
        for column in range(x1, x2):
            place = (x + column - x1, y + row - y1)
            if not (0 <= place[0] < dest_bitmap.width and 0 <= place[1] < dest_bitmap.height):
                continue
            value = source_bitmap[column, row]
            if value != skip_source_index and (skip_dest_index is None or dest_bitmap[place] != skip_dest_index):
                dest_bitmap[place] = value
