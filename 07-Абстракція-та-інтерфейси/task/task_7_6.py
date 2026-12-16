"""Задача 7.6 — Repository, Student, InMemoryRepository."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

import pytest


class Repository(ABC):
    """Interface of an entity storage."""

    @abstractmethod
    def add(self, entity):
        pass

    @abstractmethod
    def get(self, entity_id: int):
        pass

    @abstractmethod
    def all(self) -> list:
        pass

    @abstractmethod
    def remove(self, entity_id: int):
        pass


@dataclass(frozen=True)
class Student:
    """Student entity."""

    id: int
    name: str


class InMemoryRepository(Repository):
    """Repository of students stored in memory."""

    def __init__(self):
        self._students: dict[int, Student] = {}

    def add(self, entity: Student):
        if entity.id in self._students:
            raise ValueError("Student with this id already exists.")

        self._students[entity.id] = entity

    def get(self, entity_id: int) -> Student:
        return self._students[entity_id]

    def all(self) -> list[Student]:
        return list(self._students.values())

    def remove(self, entity_id: int):
        del self._students[entity_id]


def demo() -> None:
    # add and get
    repository = InMemoryRepository()
    student = Student(1, 'Ivan')
    repository.add(student)
    print('repository.get(1)', "->", repository.get(1))
    print('repository.all()', "->", repository.all())

    # remove
    repository = InMemoryRepository()
    repository.add(Student(1, 'Ivan'))
    repository.remove(1)
    print('repository.all()', "->", repository.all())


# --- тести ---

def test_cannot_create_repository():
    with pytest.raises(TypeError):
        Repository()


def test_add_and_get():
    repository = InMemoryRepository()
    student = Student(1, "Ivan")

    repository.add(student)

    assert repository.get(1) == student
    assert repository.all() == [student]


def test_duplicate_id_fails():
    repository = InMemoryRepository()
    repository.add(Student(1, "Ivan"))

    with pytest.raises(ValueError):
        repository.add(Student(1, "Olena"))


def test_remove():
    repository = InMemoryRepository()
    repository.add(Student(1, "Ivan"))

    repository.remove(1)

    assert repository.all() == []


if __name__ == "__main__":
    demo()
