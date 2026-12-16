# Author: Elizabeth Stockbauer
# Data structure #3: stack (LIFO) used for undo.


class ActionHistory:
    # Stack (LIFO): the most recent action is the first one undone.

    def __init__(self):
        self.actions = []

    def push(self, action):
        self.actions.append(action)

    def pop(self):
        # Removes and returns the most recent action, or None if empty.
        if self.is_empty():
            return None
        return self.actions.pop()

    def is_empty(self):
        return len(self.actions) == 0

    def get_length(self):
        return len(self.actions)
