from BankApp import Transaction
from Assignment_2 import SavingsAccount, CurrentAccount
from BankExceptions import DepositException, WithdrawException


class User:
    @staticmethod
    def _read_int(prompt):
        try:
            return int(input(prompt))
        except ValueError:
            print("Warning: Please enter a valid number.")
            return None

    @staticmethod
    def menu():
        print("1. Savings Account")
        print("2. Current Account")
        print("0. Exit")
        choice = User._read_int("Enter your choice: ")
        if choice is None:
            return True

        if choice == 1:
            s1 = SavingsAccount(1245, "Person1", 45000, "Savings")
            print("Enter 1 for Depositing amount")
            print("Enter 2 for Withdrawing amount")
            ch = User._read_int("Enter your choice: ")
            if ch is None:
                return True

            if ch == 1:
                amt = User._read_int("Enter the amount to deposit: ")
                if amt is None:
                    return True
                try:
                    new_balance = Transaction.deposit_to_account(s1, amt)
                    print("-" * 116)
                    print(
                        f"Amount {amt} deposited in account number {s1._acc_id}\n"
                        f"Current Balance: {new_balance}"
                    )
                    print("-" * 116)
                except DepositException as e:
                    print("Warning:", e)

            elif ch == 2:
                amt = User._read_int("Enter the amount to withdraw: ")
                if amt is None:
                    return True
                try:
                    new_balance = Transaction.withdraw_from_account(s1, amt)
                    print("-" * 116)
                    print(
                        f"Amount {amt} withdrawn from account number {s1._acc_id}\n"
                        f"Current Balance: {new_balance}"
                    )
                    print("-" * 116)
                except WithdrawException as e:
                    print("Warning:", e)

        elif choice == 2:
            c1 = CurrentAccount(1245, "Person1", 45000)
            print("Enter 1 to make a deposit in current account")
            print("Enter 2 to withdraw from current account")
            ch = User._read_int("Enter your choice: ")
            if ch is None:
                return True

            if ch == 1:
                amt = User._read_int("Enter the amount to deposit: ")
                if amt is None:
                    return True
                try:
                    new_balance = Transaction.deposit_to_account(c1, amt)
                    print(
                        f"Amount {amt} deposited in account number {c1._acc_id}\n"
                        f"Current Balance: {new_balance}"
                    )
                except DepositException as e:
                    print("Warning:", e)

            elif ch == 2:
                amt = User._read_int("Enter the amount to withdraw: ")
                if amt is None:
                    return True
                try:
                    new_balance = Transaction.withdraw_from_account(c1, amt)
                    print(
                        f"Amount {amt} withdrawn from account number {c1._acc_id}\n"
                        f"Current Balance: {new_balance}"
                    )
                except WithdrawException as e:
                    print("Warning:", e)

        elif choice == 0:
            return False
        else:
            print("Warning: Invalid menu choice.")

        return True


if __name__ == "__main__":
    while User.menu():
        pass
