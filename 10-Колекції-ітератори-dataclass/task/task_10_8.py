"""Задача 10.8 — Status, Priority, Task, by_status, next_task."""

from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """State of a task."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Importance of a task."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    """Task with a priority and a status."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self):
        """Move the task to the next status."""
        if self.status == Status.TODO:
            self.status = Status.DOING
        elif self.status == Status.DOING:
            self.status = Status.DONE


def by_status(tasks: list[Task], status: Status) -> list[Task]:
    """Return tasks with the status."""
    return [task for task in tasks if task.status == status]


def next_task(tasks: list[Task]) -> Task | None:
    """Return the unfinished task with the highest priority."""
    unfinished = (task for task in tasks if task.status != Status.DONE)

    return max(unfinished, key=lambda task: task.priority, default=None)


def demo() -> None:
    # advance stops at done
    task = Task('Lab')
    for _ in range(3):
        task.advance()
    print('task.status', "->", task.status)

    # by status
    task = Task('Lab')
    done = Task('Old lab', status=Status.DONE)
    print('by_status([task, done], Status.DONE)', "->", by_status([task, done], Status.DONE))

    # next task skips done
    high = Task('Exam', Priority.HIGH, Status.DONE)
    low = Task('Rest', Priority.LOW)
    medium = Task('Lab')
    print('next_task([high, low, medium])', "->", next_task([high, low, medium]))
    print('next_task([high])', "->", next_task([high]))


# --- тести ---

def test_advance_stops_at_done():
    task = Task("Lab")

    for _ in range(3):
        task.advance()

    assert task.status == Status.DONE


def test_by_status():
    task = Task("Lab")
    done = Task("Old lab", status=Status.DONE)

    assert by_status([task, done], Status.DONE) == [done]


def test_next_task_skips_done():
    high = Task("Exam", Priority.HIGH, Status.DONE)
    low = Task("Rest", Priority.LOW)
    medium = Task("Lab")

    assert next_task([high, low, medium]) is medium
    assert next_task([high]) is None


if __name__ == "__main__":
    demo()
