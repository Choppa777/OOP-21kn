"""Тести до задачі 12.3."""

import pytest

from task_12_3 import TodoController, TodoList, run_ui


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
