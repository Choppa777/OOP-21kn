"""Тести до задачі 10.8."""

from task_10_8 import Priority, Status, Task, by_status, next_task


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
