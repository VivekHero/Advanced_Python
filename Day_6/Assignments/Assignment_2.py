from abc import ABC,abstractmethod
from BankExceptions import DepositException,WithdrawException


class Account(ABC):
    def __init__(self, acc_id, name, balance):
        self._acc_id = acc_id
        self._name = name
        self._balance = balance
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._balance = value

    @abstractmethod
    def deposit(self, amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass

    def __str__(self):
        return f'{self._acc_id}, {self._name}, {self._balance}'

class SavingsAccount(Account):
    def __init__(self, acc_id, name, balance, acc_type):
        super().__init__(acc_id, name, balance)
        self._acc_type = acc_type

    def deposit(self, amount):
        if amount <= 0:
            raise DepositException("Deposit amount must be greater than 0")
        if amount > 100000:
            raise DepositException("You can not deposit more than 1 lakh rupees")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise WithdrawException("Withdrawal amount must be greater than 0")
        if self.balance-amount < 5000:
            raise WithdrawException("You must maintain minimum 5000 balance")
        self.balance -= amount


class CurrentAccount(Account):
    def __init__(self,acc_id,name,balance):
        super().__init__(acc_id,name,balance)

    def deposit(self,amount):
        if amount <= 0:
            raise DepositException("Deposit amount must be greater than 0")
        if amount > 200000:
            raise DepositException("Deposit Amount in current account can't be more than 200000")
        self._balance+=amount

    def withdraw(self,amount):
        if amount <= 0:
            raise WithdrawException("Withdrawal amount must be greater than 0")
        if self.balance-amount < 10000:
            raise WithdrawException("You must maintain minimum 10000 balance")
        self._balance-=amount




if __name__ == "__main__":
    s1 = SavingsAccount(123, "abc", 15000, "Savings")
    print(s1)
    w1 = CurrentAccount(4567,"Person",17000)
    print(w1)
    w1.withdraw(8000)
    print(w1.balance)
    s1.withdraw(12000)
    print(s1.balance)
