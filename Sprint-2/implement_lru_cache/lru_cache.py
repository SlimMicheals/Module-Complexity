from collections import OrderedDict


class LruCache:
    """A fixed-size cache that evicts the least recently used entry."""

    def __init__(self, limit):
        if limit <= 0:
            raise ValueError("Cache limit must be greater than zero")

        self.limit = limit
        self.entries = OrderedDict()

    def get(self, key):
        """Return a cached value, or None when the key is not present."""
        if key not in self.entries:
            return None

        self.entries.move_to_end(key)
        return self.entries[key]

    def set(self, key, value):
        """Store a value and mark its key as the most recently used."""
        if key in self.entries:
            self.entries[key] = value
            self.entries.move_to_end(key)
            return

        self.entries[key] = value

        if len(self.entries) > self.limit:
            self.entries.popitem(last=False)
