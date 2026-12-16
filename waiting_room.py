# Author: Elizabeth Stockbauer
# Data structure #2: queue (FIFO) built on collections.deque.

from collections import deque


class WaitingRoom:
    # Queue (FIFO): first patient in is the first patient called.

    def __init__(self):
        self.line = deque()

    def enqueue(self, patient):
        self.line.append(patient)

    def dequeue(self):
        # Removes and returns the front patient, or None if empty.
        if self.is_empty():
            return None
        return self.line.popleft()

    def peek(self):
        # Returns the front patient without removing them, or None.
        if self.is_empty():
            return None
        return self.line[0]

    def add_to_front(self, patient):
        # Used by undo to put a called patient back at the front.
        self.line.appendleft(patient)

    def remove_last(self):
        # Used by undo to take back the most recent check-in.
        if self.is_empty():
            return None
        return self.line.pop()

    def is_empty(self):
        return len(self.line) == 0

    def get_length(self):
        return len(self.line)

    def to_list(self):
        return list(self.line)
