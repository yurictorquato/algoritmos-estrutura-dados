from __future__ import annotations
from collections.abc import Sequence


class ListNode:
    def __init__(self, obj: object) -> None:
        self.value = obj
        self.next_node: ListNode | None = None


class LinkedList(Sequence):
    """Class to implement a linked list."""

    def __init__(self) -> None:
        self.head: ListNode | None = None
        self._size = 0

    def add(self, value: object) -> None:
        """Add a new object to the head of the linked list."""

        new_node = ListNode(value)
        new_node.next_node = self.head
        self.head = new_node
        self._size += 1

    def delete(self) -> object:
        """Remove the node at the head of the list and return its value."""

        if self.head is None:
            return None

        removed_node = self.head
        self.head = self.head.next_node
        self._size -= 1
        removed_node.next_node = None

        return removed_node.value

    def __len__(self):
        return self._size

    def __getitem__(self, item):
        print("getitem called.")

        if isinstance(item, int):
            if item < 0:
                item += self._size
            if (item < 0) or (item >= self._size):
                raise IndexError("LinkedList index out of range.")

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
            raise TypeError(f"LinkedList indices must be integers or slices, not {type(item).__name__}")

    def __iter__(self):
        print("iter called")

        current = self.head
        while current is not None:
            print("\tLooping...")

            yield current.value
            current = current.next_node
