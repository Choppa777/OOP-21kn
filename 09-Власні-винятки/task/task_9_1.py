"""Задача 9.1 — BankError, InsufficientFundsError, AccountClosedError, IncorrectAmountError, Account."""

import pytest


class BankError(Exception):
    """Base error of the bank."""


class InsufficientFundsError(BankError):
    """There is not enough money on the account."""

    def __init__(self, balance: float, needed: float):
        """Remember the balance and the needed amount."""
        super().__init__(f"Not enough money: {balance} < {needed}.")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Operation on a closed account."""

    def __init__(self):
        """Create the error."""
        super().__init__("Account is closed.")


class IncorrectAmountError(BankError):
    """Amount is not positive."""

    def __init__(self, amount: float):
        """Remember the incorrect amount."""
        super().__init__(f"Amount must be positive, got {amount}.")
        self.amount = amount


class Account:
    """Bank account that can be closed."""

    def __init__(self):
        """Create an empty open account."""
        self.balance = 0.0
        self.is_closed = False

    def deposit(self, amount: float):
        """Put money to the account."""
        self._check_operation(amount)
        self.balance += amount

    def withdraw(self, amount: float):
        """Take money from the account."""
        self._check_operation(amount)

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

    def close(self):
        """Close the account."""
        self.is_closed = True

    def _check_operation(self, amount: float):
        """Check that the account is open and amount is positive."""
        if self.is_closed:
            raise AccountClosedError()

        if amount <= 0:
            raise IncorrectAmountError(amount)


def demo() -> None:
    # withdraw
    account = Account()
    account.deposit(100)
    account.withdraw(100)
    print('account.balance', "->", account.balance)


# --- тести ---

def test_withdraw_too_much_keeps_data():
    account = Account()
    account.deposit(100)

    with pytest.raises(InsufficientFundsError) as info:
        account.withdraw(150)

    assert (info.value.balance, info.value.needed) == (100, 150)


def test_closed_account():
    account = Account()
    account.close()

    with pytest.raises(AccountClosedError):
        account.deposit(1)


@pytest.mark.parametrize("amount", [-1, 0, 10])
def test_bank_error_catches_all(amount):
    with pytest.raises(BankError):
        Account().withdraw(amount)


def test_withdraw():
    account = Account()
    account.deposit(100)

    account.withdraw(100)

    assert account.balance == 0


if __name__ == "__main__":
    demo()
