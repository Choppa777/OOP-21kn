"""Тести до задачі 11.5."""

import pytest

from task_11_5 import (
    Discount,
    EmployeeDiscount,
    price,
    RegularDiscount,
    StudentDiscount,
    VipDiscount,
)


@pytest.mark.parametrize("discount, expected", [
    (RegularDiscount(), 100), (VipDiscount(), 80),
    (StudentDiscount(), 90), (EmployeeDiscount(), 70),
])
def test_price(discount, expected):
    assert price(discount, 100) == expected


def test_new_discount_needs_no_changes():
    class HalfDiscount(Discount):
        rate = 0.5

    assert price(HalfDiscount(), 100) == 50


def test_negative_amount_fails():
    with pytest.raises(ValueError):
        price(VipDiscount(), -1)
