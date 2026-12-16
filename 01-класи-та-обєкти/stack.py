"""Задача 1.7 — клас Stack."""


class Stack:
    """Стек цілих чисел (LIFO)."""

    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, x: int) -> None:
        """Додає елемент на вершину."""
        self._items.append(int(x))

    def pop(self) -> int | None:
        """Знімає і повертає верхній елемент або None."""
        if not self._items:
            return None
        return self._items.pop()

    def peek(self) -> int | None:
        """Повертає верхній елемент без видалення або None."""
        if not self._items:
            return None
        return self._items[-1]

    def size(self) -> int:
        """Кількість елементів."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Чи порожній стек."""
        return not self._items

    def __repr__(self) -> str:
        return f"Stack({self._items})"


def demo() -> None:
    s1 = Stack()
    s2 = Stack()
    s1.push(10)
    s1.push(20)
    print("s1 peek:", s1.peek(), "size:", s1.size())
    print("s1 pop:", s1.pop())
    print("s2 empty?", s2.is_empty())


# --- тести ---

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


if __name__ == "__main__":
    demo()
