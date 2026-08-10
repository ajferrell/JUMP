from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


CENT = Decimal("0.01")


def money(amount):
    return Decimal(amount).quantize(CENT)


def dollars(amount):
    return f"${money(amount):,.2f}"


@dataclass
class TransactionRecord:
    kind: str
    amount: Decimal
    balance_after: Decimal
    note: str = ""
    timestamp: datetime = None

    def __post_init__(self):
        self.timestamp = self.timestamp or datetime.now()

    def __str__(self):
        note = f" - {self.note}" if self.note else ""
        return (
            f"{self.timestamp:%Y-%m-%d %H:%M:%S} | "
            f"{self.kind:<8} | {dollars(self.amount):>10} | "
            f"Balance: {dollars(self.balance_after)}{note}"
        )


class Transaction(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


class Account(Transaction, ABC):
    _next_number = 1000

    def __init__(self, owner_name, opening_balance=0):
        self._account_number = self._new_account_number()
        self._owner_name = owner_name.strip()
        self._balance = money(opening_balance)
        self._history = []

        if not self._owner_name:
            raise ValueError("Owner name cannot be blank.")
        if self._balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self._record("OPEN", self._balance)

    @classmethod
    def _new_account_number(cls):
        Account._next_number += 1
        return f"ACCT-{Account._next_number}"

    @property
    def account_number(self):
        return self._account_number

    @property
    def owner_name(self):
        return self._owner_name

    @property
    def balance(self):
        return self._balance

    @property
    @abstractmethod
    def account_type(self):
        pass

    def deposit(self, amount):
        amount = self._positive_amount(amount)
        self._balance += amount
        self._record("DEPOSIT", amount)

    @abstractmethod
    def withdraw(self, amount):
        pass

    def get_balance(self):
        return self.balance

    def details(self):
        return (
            f"{self.account_number} | {self.account_type} | "
            f"{self.owner_name} | {dollars(self.balance)}"
        )

    def history(self):
        return "\n".join(str(item) for item in self._history)

    def _record(self, kind, amount, note=""):
        self._history.append(TransactionRecord(kind, amount, self.balance, note))

    def _positive_amount(self, amount):
        amount = money(amount)
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return amount


class CheckingAccount(Account):
    OVERDRAFT_LIMIT = Decimal("100.00")

    @property
    def account_type(self):
        return "Checking"

    def withdraw(self, amount):
        amount = self._positive_amount(amount)
        if self.balance - amount < -self.OVERDRAFT_LIMIT:
            return False

        self._balance -= amount
        self._record("WITHDRAW", amount)
        return True


class SavingsAccount(Account):
    MINIMUM_BALANCE = Decimal("25.00")

    @property
    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        amount = self._positive_amount(amount)
        if self.balance - amount < self.MINIMUM_BALANCE:
            return False

        self._balance -= amount
        self._record("WITHDRAW", amount)
        return True
