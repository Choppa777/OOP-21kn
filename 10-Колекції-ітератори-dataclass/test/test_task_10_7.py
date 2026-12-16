"""Тести до задачі 10.7."""

import pytest

from task_10_7 import BST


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
