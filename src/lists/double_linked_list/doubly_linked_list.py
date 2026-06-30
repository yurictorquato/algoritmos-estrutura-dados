from __future__ import annotations


class DoubleLinkNode:
    def __init__(self, obj: object) -> None:
        self.value = obj
        self.next_node: DoubleLinkNode | None = None
        self.previous_node: DoubleLinkNode | None = None


class DoublyLinkedList:
    """Class to implement a doubly linked list."""

    def __init__(self) -> None:
        self.head: DoubleLinkNode | None = None
        self.tail: DoubleLinkNode | None = None
        self._size: int = 0

    def add(self, value: object) -> None:
        """Add a new object to the head of the linked list."""
        new_node = DoubleLinkNode(value)

        if self.tail is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node

        self.head = new_node
        self._size += 1

    def pop(self) -> object:
        """Delete the node at the head of the list and return its value."""
        if self.head is None:
            raise IndexError("Pop from empty list.")

        removed_node = self.head
        self.head = self.head.next_node

        if self.head is None:
            # The list is now empty
            self.tail = None
        else:
            self.head.previous_node = None

        self._size -= 1
        removed_node.next_node = None

        return removed_node.value

    def __len__(self):
        return self._size

    def __getitem__(self, item):
        print("Getitem called.")

        if isinstance(item, int):
            if item < 0:
                item += self._size
            if (item < 0) or (item >= self._size):
                raise IndexError("DoublyLinkedList index out of range.")

            current = self.head
            current_position = 0
            while current_position < item:
                print("\tLopping...")

                current = current.next_node
                current_position += 1

            return current.value
        elif isinstance(item, slice):
            raise NotImplementedError
        else:
            raise TypeError(f"DoublyLinkedList indices must be integers or slices, not {type(item).__name__}")

    def __iter__(self):
        print("Iter called.")

        current = self.head
        while current is not None:
            print("\tLooping...")
            yield current.value
            current = current.next_node

    def __reversed__(self):
        print("Reversed called.")

        current = self.tail
        while current is not None:
            print("\tLopping backwards...")
            yield current.value
            current = current.previous_node
