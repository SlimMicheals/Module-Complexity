class Node:
    """A value and its links to neighbouring nodes in a linked list."""

    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None


class LinkedList:
    """A doubly linked list that supports constant-time removal."""

    def __init__(self):
        self.head = None
        self.tail = None

    def push_head(self, value):
        """Add a value at the head and return its node as a removal handle."""
        node = Node(value)
        node.next = self.head

        if self.head is None:
            self.tail = node
        else:
            self.head.previous = node

        self.head = node
        return node

    def pop_tail(self):
        """Remove and return the tail value, or None when the list is empty."""
        if self.tail is None:
            return None

        old_tail = self.tail
        self.tail = old_tail.previous

        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None

        old_tail.next = None
        old_tail.previous = None
        return old_tail.value

    def remove(self, node):
        """Remove a node previously returned by push_head."""
        if node.previous is None:
            self.head = node.next
        else:
            node.previous.next = node.next

        if node.next is None:
            self.tail = node.previous
        else:
            node.next.previous = node.previous

        node.next = None
        node.previous = None
