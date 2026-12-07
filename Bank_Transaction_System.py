class BankAccount:
    def __init__(self, account_no, name, balance):
        self.name = name
        self.balance = balance
        self.history = []
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        self.balance += amount
        self.history.append("Deposited: " + str(amount))
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful!")
    def display(self):
        print("Account:", self.account_no)
        print("Name:", self.name)
        print("Balance:", self.balance)
    def show_history(self):
        for transaction in self.history:
            print(transaction)
class Bank:
    def __init__(self):
        self.accounts = {}
    def create_account(self, account_no, name, balance):
        if account_no in self.accounts:
            print("Account already exists!")
        elif balance < 0:
            print("Invalid balance!")
            self.accounts[account_no] = BankAccount(
    def transfer(self, sender, receiver, amount):
        if sender not in self.accounts or receiver not in self.accounts:
        if amount <= 0:
            return
        b = self.accounts[receiver]
            b.balance += amount
    print("5. Check Balance")
    if choice == "1":
        bank.create_account(acc, name, amount)
        receiver = input("Receiver account: ")
    elif choice == "5":
        acc = input("Account number: ")
        if acc in bank.accounts:
            bank.accounts[acc].display()
        else:
            print("Account not found!")
    elif choice == "6":
        acc = input("Account number: ")
        if acc in bank.accounts:
            bank.accounts[acc].show_history()
        else:
            print("Account not found!")
    elif choice == "7":
        break
