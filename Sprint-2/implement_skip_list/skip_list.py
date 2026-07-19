import random


class Node:
    """A value and its forward links at each skip-list level."""

    def __init__(self, value, level):
        self.value = value
        self.forward = [None] * level


class SkipList:
    """A sorted collection with average O(log n) insertion and lookup."""

    MAX_LEVEL = 32
    LEVEL_PROBABILITY = 0.5

    def __init__(self):
        self.head = Node(None, self.MAX_LEVEL)
        self.level = 1

    def _random_level(self):
        """Choose a node height by repeatedly flipping a virtual coin."""
        level = 1
        while (
            level < self.MAX_LEVEL
            and random.random() < self.LEVEL_PROBABILITY
        ):
            level += 1
        return level

    def insert(self, value):
        """Insert a value in sorted order, ignoring duplicate values."""
        previous_nodes = [None] * self.MAX_LEVEL
        current = self.head

        for level in range(self.level - 1, -1, -1):
            while (
                current.forward[level] is not None
                and current.forward[level].value < value
            ):
                current = current.forward[level]
            previous_nodes[level] = current

        current = current.forward[0]
        if current is not None and current.value == value:
            return

        new_level = self._random_level()
        if new_level > self.level:
            for level in range(self.level, new_level):
                previous_nodes[level] = self.head
            self.level = new_level

        new_node = Node(value, new_level)
        for level in range(new_level):
            new_node.forward[level] = previous_nodes[level].forward[level]
            previous_nodes[level].forward[level] = new_node

    def contains(self, value):
        """Return True when value is present in the skip list."""
        current = self.head

        for level in range(self.level - 1, -1, -1):
            while (
                current.forward[level] is not None
                and current.forward[level].value < value
            ):
                current = current.forward[level]

        current = current.forward[0]
        return current is not None and current.value == value

    def __contains__(self, value):
        return self.contains(value)

    def to_list(self):
        """Return all values in ascending order."""
        values = []
        current = self.head.forward[0]

        while current is not None:
            values.append(current.value)
            current = current.forward[0]

        return values
