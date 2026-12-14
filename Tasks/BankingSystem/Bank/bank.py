# - __maintain total amount of money that bank has__

from .account import Account
from .login_logout import LoginLogout
from .transaction import Transaction
from . import Data

class Bank:

    def __init__(self):
        self.login_logout = LoginLogout()

    def validate_acc_num(self, account_number):
        try:
            return int(account_number)
        except (ValueError, TypeError):
            print("Invalid account number. Please enter a valid integer.")
            return None

    def open_account(self, name, password, balance=0):

        if balance < 0:
            print("Initial balance cannot be negative.")
            return None
        
        account = Account(name, password, balance)
        Data.accounts[account.account_number] = account
        Data.bank_balance += balance

        print(f"Account opened successfully! Account Number: {account.account_number}")
        return account.account_number

    def find_account(self, account_number):

        account_number = self.validate_acc_num(account_number)

        if account_number is None:
            return None

        if account_number in Data.accounts:
            return Data.accounts[account_number]
        print("Account not found.")
        return None

    def display_account_details(self):
        account = self.get_logged_in_account()

        # account = self.find_account(account_number)

        if account:
            account.display_details()

    def login(self, account_number, password):
        account_number  = self.validate_acc_num(account_number)

        if account_number is not None:
            return self.login_logout.login(account_number, password)

    def logout(self):
        self.login_logout.logout()

    def get_logged_in_account(self):
        account = self.login_logout.logg_in_account
        if account is None:
            print("No account is currently logged in.")
            return None
        if account.status != "active":
            print("Logged-in account is not active.")
            return None
        return account

    def deposit(self, amount):
        account = self.get_logged_in_account()

        if account:
            if amount <= 0:
                print("Deposit amount must be positive.")
                return
            account.balance += amount
            Data.bank_balance += amount

            Transaction.record(account.account_number, "deposit", amount)

            print(f"Deposited {amount} to account {account.account_number}. New balance: {account.balance}")


    def withdraw(self, amount):

        account = self.get_logged_in_account()
        # account = self.find_account(account_number)

        if account:
            if amount <= 0:
                print("Withdrawal amount must be positive.")
                return
            if account.balance >= amount:
                account.balance -= amount
                Data.bank_balance -= amount

                Transaction.record(account.account_number, "withdraw", amount)

                print(f"Withdrew {amount} from account {account.account_number} \nNew balance: {account.balance}")
            else:
                print("Insufficient funds.")
                return


    def transfer(self, to_account_number, amount):
        from_account = self.get_logged_in_account()

        if self.validate_acc_num(to_account_number) is None:
            return

        to_account = self.find_account(to_account_number)

        if to_account is None or to_account.status != "active":
            print("Receiver account is not active or does not exist.")
            return
        if from_account.account_number == to_account_number:
            print("Cannot transfer to the same account.")
            return

        if from_account and to_account:
            if amount <= 0:
                print("Transfer amount must be positive.")
                return
            if from_account.balance >= amount:
                from_account.balance -= amount
                to_account.balance += amount

                Transaction.record(from_account.account_number, "transferred", amount)
                Transaction.record(to_account.account_number, "received", amount)

                print(f"Transferred {amount} from account {from_account.account_number} to account {to_account.account_number}.")
            else:
                print("Insufficient funds.")
                return

    def display_transactions(self):
        account = self.get_logged_in_account()
        # account = self.find_account(account_number)

        if account:
            transactions = Data.transactions.get(account.account_number, [])
            if not transactions:
                print("No transactions found for this account.")
                return
            print(f"Transactions for account {account.account_number}:")
            for transaction in transactions:
                print(transaction)


    def close_account(self):
        account = self.get_logged_in_account()
        # account = self.find_account(account_number)

        if account:
            if account.balance > 0:
                print("Account cannot be closed. Please withdraw all funds before closing the account.")
                return
            account.status = "closed"
            print(f"Account {account.account_number} has been closed.")

            self.login_logout.logout()

    def display_bank_balance(self):
        print(f"Bank Balance: {Data.bank_balance}")
        return Data.bank_balance

    
            
# print(f"Bank Balance: {Data.bank_balance}")
# print(f"Account Details: {Data.accounts[10001].getdetails()}")