# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected by convention
        self.__balance = float(opening_balance)  # private attribute
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited: {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn: {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid transfer amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def show_details(self):
        print("Account:", self._account_number)
        print(f"Balance: ₹{self.__balance:.2f}")
        print("Transactions:", self.history)


accounts = {}
while True:
    print("\n1.Create account  2.Deposit  3.Withdraw  4.Transfer")
    print("5.Show account  6.Update interest rate  7.Show total accounts  0.Exit")
    choice = input("Choose: ")

    if choice == "0":
        break
    elif choice == "1":
        number = input("Enter 6-12 digit account number: ")
        if number in accounts:
            print("Account already exists.")
            continue
        try:
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, balance)
            print("Account created.")
        except ValueError as error:
            print("Error:", error)
    elif choice in {"2", "3", "4", "5"}:
        number = input("Enter account number: ")
        if number not in accounts:
            print("Account not found.")
            continue
        account = accounts[number]
        if choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        elif choice == "4":
            receiver_number = input("Receiver account number: ")
            if receiver_number not in accounts:
                print("Receiver account not found.")
            else:
                account.transfer(accounts[receiver_number], float(input("Amount: ")))
        else:
            account.show_details()
    elif choice == "6":
        try:
            rate = float(input("New annual interest rate (e.g. 0.05): "))
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated.")
        except ValueError as error:
            print("Error:", error)
    elif choice == "7":
        print("Total accounts:", BankAccount.total_accounts)
        print("Current interest rate:", BankAccount.interest_rate)
    else:
        print("Invalid choice.")
