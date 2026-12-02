"""Illustrative reference for properties and an abstract interface."""


from abc import ABC, abstractmethod


class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        raise NotImplementedError


class DemoPayment(PaymentMethod):
    def pay(self, amount):
        return f"Demo payment: {amount:.2f}"


def main():
    account = BankAccount(500)
    account.deposit(100)
    print(f"Balance: {account.balance}")
    print(DemoPayment().pay(250))
    try:
        account.balance = -1
    except ValueError as error:
        print(error)
    print(f"Balance preserved: {account.balance}")


if __name__ == "__main__":
    main()
