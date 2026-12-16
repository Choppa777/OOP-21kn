"""Задача 12.3 — TodoList, TodoController, run_ui."""

import pytest


class TodoList:
    """Information Expert: stores tasks and knows nothing about UI."""

    def __init__(self):
        """Create an empty list."""
        self._tasks: list[tuple[str, bool]] = []

    def add(self, text: str):
        """Add a task."""
        if not text.strip():
            raise ValueError("Task can't be empty.")

        self._tasks.append((text.strip(), False))

    def complete(self, number: int):
        """Mark a task as done. Numbers start from 1."""
        if not 1 <= number <= len(self._tasks):
            raise ValueError("No such task.")

        text, _ = self._tasks[number - 1]
        self._tasks[number - 1] = (text, True)

    def tasks(self) -> tuple[tuple[str, bool], ...]:
        """Return all tasks."""
        return tuple(self._tasks)


class TodoController:
    """Controller: receives commands from UI and calls the model."""

    def __init__(self, todo_list: TodoList):
        """Create a controller."""
        self._todo_list = todo_list

    def handle(self, command: str) -> str:
        """Execute a command and return a text answer."""
        name, _, argument = command.strip().partition(" ")

        try:
            return self._execute(name, argument)
        except ValueError as error:
            return f"Error: {error}"

    def _execute(self, name: str, argument: str) -> str:
        """Choose an action by the command name."""
        if name == "add":
            self._todo_list.add(argument)
            return "Added"

        if name == "done":
            self._todo_list.complete(int(argument))
            return "Done"

        if name == "list":
            return self._show()

        return "Unknown command"

    def _show(self) -> str:
        """Return tasks as text."""
        rows = [f"{number}. [{'x' if is_done else ' '}] {text}"
                for number, (text, is_done)
                in enumerate(self._todo_list.tasks(), start=1)]

        return "\n".join(rows) or "No tasks"


def run_ui(controller: TodoController, lines: list[str]) -> list[str]:
    """Pass lines to the controller and return its answers."""
    return [controller.handle(line) for line in lines]


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

@pytest.fixture
def controller():
    return TodoController(TodoList())


def test_add_done_list(controller):
    answers = run_ui(controller, ["add Do lab", "done 1", "list"])

    assert answers == ["Added", "Done", "1. [x] Do lab"]


@pytest.mark.parametrize("command", ["add", "done 5", "done abc"])
def test_incorrect_command_returns_error(controller, command):
    assert controller.handle(command).startswith("Error")


def test_unknown_and_empty(controller):
    assert controller.handle("remove 1") == "Unknown command"
    assert controller.handle("list") == "No tasks"


if __name__ == "__main__":
    demo()
