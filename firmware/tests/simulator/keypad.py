"""Stand-in for the key scanner: a test adds the events."""

from collections import deque, namedtuple

Event = namedtuple("Event", ("key_number", "pressed"))
last = None


class EventQueue:
    def __init__(self):
        self.waiting = deque()

    def get(self):
        return self.waiting.popleft() if self.waiting else None


class Keys:
    def __init__(self, pins, *, value_when_pressed, pull=True, interval=0.02, max_events=64, debounce_threshold=1):
        global last
        self.pins = pins
        self.events = EventQueue()
        last = self

    def move(self, key, pressed):
        self.events.waiting.append(Event(key, pressed))
