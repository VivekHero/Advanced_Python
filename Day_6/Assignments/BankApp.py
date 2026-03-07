from Assignment_2 import Account,SavingsAccount,CurrentAccount

class Transaction(Account):

    @staticmethod
    def deposit_to_account(account:Account,amount):
        account.deposit(amount)
        return account.balance
    @staticmethod
    def withdraw_from_account(account:Account,amount):
        account.withdraw(amount)
        return account.balance

if __name__=="__main__":
    currentAccount1 = CurrentAccount(1,"Alice",45000)
    savingAccount1 = SavingsAccount(1,"Bob",45000,"Savings")
    print(Transaction.deposit_to_account(currentAccount1,1200000))

