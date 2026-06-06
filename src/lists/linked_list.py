from __future__ import annotations
from collections.abc import Sequence


class ListNode:
    def __init__(self, obj: object) -> None:
        self.value = obj
        self.next_node: ListNode | None = None


class LinkedList:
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
