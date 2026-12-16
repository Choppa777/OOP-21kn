"""Тести до задачі 6.5."""

from task_6_5 import (
    CensorFormatter,
    Pipeline,
    ReverseFormatter,
    TrimFormatter,
    UpperFormatter,
)


def test_censor():
    assert CensorFormatter(["bad"]).format("a bad day") == "a *** day"


def test_pipeline_applies_in_order():
    pipeline = Pipeline(
        [TrimFormatter(), UpperFormatter(), ReverseFormatter()])

    assert pipeline.format(" abc ") == "CBA"


def test_empty_pipeline():
    assert Pipeline([]).format("abc") == "abc"
