"""Тести до задачі 7.7."""

from io import StringIO

import pytest

from task_7_7 import (
    ListLogger,
    LogLevel,
    Logger,
    NullLogger,
    OrderService,
    StreamLogger,
)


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
