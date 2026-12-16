"""Тести до задачі 6.4."""

import pytest

from task_6_4 import Card, cheapest, Crypto, PayPal


@pytest.mark.parametrize("method, fee", [
    (Card(), 15), (PayPal(), 35), (Crypto(), 5),
])
def test_pay(method, fee):
    assert method.pay(1000) == (1000 + fee, fee)


def test_cheapest():
    crypto = Crypto()

    assert cheapest([Card(), crypto, PayPal()], 100) is crypto


def test_incorrect_amount_fails():
    with pytest.raises(ValueError):
        Card().pay(0)
