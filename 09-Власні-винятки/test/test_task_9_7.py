"""Тести до задачі 9.7."""

import pytest

from task_9_7 import ensures, ContractError, isqrt, Stack


@pytest.mark.parametrize("n, root", [(0, 0), (15, 3), (16, 4)])
def test_isqrt(n, root):
    assert isqrt(n) == root


def test_negative_number_breaks_contract():
    with pytest.raises(ContractError):
        isqrt(-1)


def test_pop_empty_stack_breaks_contract():
    with pytest.raises(ContractError):
        Stack().pop()


def test_ensures_checks_result():
    @ensures(lambda result: result > 0, "result must be positive")
    def zero():
        return 0

    with pytest.raises(ContractError):
        zero()
