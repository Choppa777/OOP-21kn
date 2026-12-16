"""Задача 7.7 — LogLevel, Logger, ListLogger, NullLogger, OrderService…"""

from abc import ABC, abstractmethod
from enum import Enum
from io import StringIO
from typing import TextIO

import pytest


class LogLevel(Enum):
    """Importance of a log message."""

    INFO = "INFO"
    ERROR = "ERROR"


class Logger(ABC):
    """Interface of a logger."""

    @abstractmethod
    def log(self, level: LogLevel, msg: str):
        pass


class ListLogger(Logger):
    """Logger that saves messages to a list."""

    def __init__(self):
        self.entries: list[tuple[LogLevel, str]] = []

    def log(self, level: LogLevel, msg: str):
        self.entries.append((level, msg))


class NullLogger(Logger):
    """Logger that does nothing."""

    def log(self, level: LogLevel, msg: str):
        pass


class OrderService:
    """Places orders and logs the results."""

    def __init__(self, logger: Logger):
        self.logger = logger

    def place_order(self, item: str, quantity: int) -> bool:
        if not item or quantity <= 0:
            self.logger.log(LogLevel.ERROR, "Incorrect order.")
            return False

        self.logger.log(LogLevel.INFO, f"Order: {quantity} x {item}")

        return True


class StreamLogger(Logger):
    """Logger that writes messages to a stream."""

    def __init__(self, stream: TextIO):
        self.stream = stream

    def log(self, level: LogLevel, msg: str):
        self.stream.write(f"[{level.value}] {msg}\n")


def demo() -> None:
    # logs error for incorrect order
    logger = ListLogger()
    print("OrderService(logger).place_order('pen', 0)", "->", OrderService(logger).place_order('pen', 0))
    print('logger.entries[0][0]', "->", logger.entries[0][0])

    # stream logger
    stream = StringIO()
    OrderService(StreamLogger(stream)).place_order('pen', 1)
    print('stream.getvalue()', "->", stream.getvalue())

    # null logger
    print("OrderService(NullLogger()).place_order('pen', 1)", "->", OrderService(NullLogger()).place_order('pen', 1))


# --- тести ---

def test_cannot_create_logger():
    with pytest.raises(TypeError):
        Logger()


def test_logs_error_for_incorrect_order():
    logger = ListLogger()

    assert not OrderService(logger).place_order("pen", 0)
    assert logger.entries[0][0] == LogLevel.ERROR


def test_stream_logger():
    stream = StringIO()

    OrderService(StreamLogger(stream)).place_order("pen", 1)

    assert stream.getvalue() == "[INFO] Order: 1 x pen\n"


def test_null_logger():
    assert OrderService(NullLogger()).place_order("pen", 1)


if __name__ == "__main__":
    demo()
