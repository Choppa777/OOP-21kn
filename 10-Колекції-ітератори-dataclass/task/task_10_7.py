"""Задача 10.7 — Node, BST."""

from dataclasses import dataclass

import pytest


@dataclass
class Node:
    """Node of a binary tree."""

    value: int
    left: "Node | None" = None
    right: "Node | None" = None

    def insert(self, value: int) -> bool:
        """Insert a value. Return False if it already exists."""
        if value == self.value:
            return False

        side = "left" if value < self.value else "right"
        child = getattr(self, side)

        if child is None:
            setattr(self, side, Node(value))
            return True

        return child.insert(value)

    def height(self) -> int:
        """Return number of levels starting from this node."""
        children = (self.left, self.right)

        return 1 + max(
            (child.height() for child in children if child), default=0)

    def __iter__(self):
        """Yield values from the smallest one."""
        if self.left:
            yield from self.left

        yield self.value

        if self.right:
            yield from self.right


class BST:
    """Binary search tree without duplicates."""

    def __init__(self):
        """Create an empty tree."""
        self._root: Node | None = None
        self._size = 0

    def insert(self, value: int):
        """Insert a value to the tree."""
        if self._root is None:
            self._root = Node(value)
            self._size = 1
        elif self._root.insert(value):
            self._size += 1

    def __contains__(self, value: int) -> bool:
        """Search the value in the tree."""
        node = self._root

        while node and node.value != value:
            node = node.left if value < node.value else node.right

        return node is not None

    def __len__(self) -> int:
        """Return number of values."""
        return self._size

    def __iter__(self):
        """Yield values in sorted order."""
        if self._root:
            yield from self._root

    def height(self) -> int:
        """Return number of levels."""
        return self._root.height() if self._root else 0

    def min(self) -> int:
        """Return the smallest value."""
        return self._find_edge("left")

    def max(self) -> int:
        """Return the biggest value."""
        return self._find_edge("right")

    def _find_edge(self, side: str) -> int:
        """Go to one side as far as possible."""
        if self._root is None:
            raise ValueError("Tree is empty.")

        node = self._root

        while getattr(node, side):
            node = getattr(node, side)

        return node.value


def demo() -> None:
    # iterates in order
    print('list(create_tree())', "->", list(create_tree()))

    # len contains and height
    tree = create_tree()
    print('len(tree)', "->", len(tree))
    print('tree.height()', "->", tree.height())

    # min and max
    tree = create_tree()
    print('(tree.min(), tree.max())', "->", (tree.min(), tree.max()))


# --- тести ---

def create_tree() -> BST:
    tree = BST()

    for value in [5, 3, 8, 1, 4, 3]:
        tree.insert(value)

    return tree


def test_iterates_in_order():
    assert list(create_tree()) == [1, 3, 4, 5, 8]


def test_len_contains_and_height():
    tree = create_tree()

    assert len(tree) == 5
    assert 4 in tree
    assert 7 not in tree
    assert tree.height() == 3


def test_min_and_max():
    tree = create_tree()

    assert (tree.min(), tree.max()) == (1, 8)


def test_empty_tree():
    assert BST().height() == 0
    with pytest.raises(ValueError):
        BST().min()


if __name__ == "__main__":
    demo()
