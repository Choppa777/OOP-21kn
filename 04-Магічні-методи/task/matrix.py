"""Тема 04 — Matrix."""

import pytest


class Matrix:
    """Immutable matrix of numbers."""

    def __init__(self, rows: list[list[float]]):
        if not rows or not rows[0]:
            raise ValueError("Matrix can't be empty.")

        if any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("Rows must have the same length.")

        self._rows = tuple(tuple(row) for row in rows)

    @property
    def size(self) -> tuple[int, int]:
        return len(self._rows), len(self._rows[0])

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        if self.size != other.size:
            raise ValueError("Matrices must have the same size.")

        return Matrix([[a + b for a, b in zip(first, second)]
                       for first, second in zip(self._rows, other._rows)])

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Matrix([[item * other for item in row]
                           for row in self._rows])

        if isinstance(other, Matrix):
            return self._multiply(other)

        return NotImplemented

    def __rmul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return self * number

    def __getitem__(self, position: tuple[int, int]) -> float:
        row, column = position

        return self._rows[row][column]

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        return self._rows == other._rows

    def __str__(self):
        return "\n".join(" ".join(map(str, row)) for row in self._rows)

    def __repr__(self):
        return f"Matrix({[list(row) for row in self._rows]})"

    def _multiply(self, other: "Matrix") -> "Matrix":
        if self.size[1] != other.size[0]:
            raise ValueError("Sizes don't allow multiplication.")

        columns = list(zip(*other._rows))

        return Matrix([[sum(a * b for a, b in zip(row, column))
                        for column in columns] for row in self._rows])


def demo() -> None:
    # add
    matrix = Matrix([[1, 2], [3, 4]])
    print('matrix + matrix', "->", matrix + matrix)

    # multiply
    matrix = Matrix([[1, 2], [3, 4]])
    print('2 * matrix == matrix * 2 == Matrix([[2, 4], [6, 8]])', "->", 2 * matrix == matrix * 2 == Matrix([[2, 4], [6, 8]]))
    print('matrix * Matrix([[5], [6]])', "->", matrix * Matrix([[5], [6]]))

    # get item
    print('Matrix([[1, 2], [3, 4]])[1, 0]', "->", Matrix([[1, 2], [3, 4]])[1, 0])


# --- тести ---

def test_add():
    matrix = Matrix([[1, 2], [3, 4]])

    assert matrix + matrix == Matrix([[2, 4], [6, 8]])


def test_multiply():
    matrix = Matrix([[1, 2], [3, 4]])

    assert 2 * matrix == matrix * 2 == Matrix([[2, 4], [6, 8]])
    assert matrix * Matrix([[5], [6]]) == Matrix([[17], [39]])


def test_get_item():
    assert Matrix([[1, 2], [3, 4]])[1, 0] == 3


def test_different_sizes_fail():
    with pytest.raises(ValueError):
        Matrix([[1]]) + Matrix([[1, 2]])


if __name__ == "__main__":
    demo()
