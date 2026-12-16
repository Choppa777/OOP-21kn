"""Тести для Stack (задача 1.7)."""

from stack import Stack


def test_empty_stack() -> None:
    s = Stack()
    assert s.is_empty()
    assert s.size() == 0
    assert s.peek() is None
    assert s.pop() is None


def test_push_pop() -> None:
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.pop() is None


def test_peek_does_not_remove() -> None:
    s = Stack()
    s.push(5)
    assert s.peek() == 5
    assert s.peek() == 5
    assert s.size() == 1


def test_lifo_order() -> None:
    s = Stack()
    for i in range(5):
        s.push(i)
    result = [s.pop() for _ in range(5)]
    assert result == [4, 3, 2, 1, 0]


def test_size_after_ops() -> None:
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.size() == 2
    s.pop()
    assert s.size() == 1
    s.pop()
    assert s.size() == 0
    assert s.is_empty()


def test_push_zero() -> None:
    s = Stack()
    s.push(0)
    assert s.peek() == 0
    assert s.pop() == 0


def test_independence() -> None:
    a = Stack()
    b = Stack()
    a.push(1)
    assert a.size() == 1
    assert b.is_empty()
