class Banking:

    bank_name = "National Bank"
    interest = 0.05
    total_accounts = 0
    total_balance = 0

    def __init__(self, name, balance=0.00):
        self.name = name
        self.balance = balance
        Banking.total_accounts += 1
        Banking.total_balance += balance
        print(f"Account Created for {self.name} with balance of ${self.balance:.2f}")

    def deposit(self,amount):
        if amount <= 0:
            print("Invalid Deposit Amount!")
            return
        self.balance += amount
        Banking.total_balance += amount
        print(f"{self.name} deposited ${amount:.2f} and the current balance is ${self.balance:.2f}")

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient Balance!!")
            return
        if amount <= 0:
            print("Invalid amount")
            return
        self.balance -= amount
        Banking.total_balance -= amount
        print(f"{self.name} withdrew ${amount:.2f} and the current balance is ${self.balance:.2f}")

    def transfer(self, other_account, amount):
        if amount > self.balance:
            print(f"Transfer Failed !! \n {self.name} has Insufficient Balance!")
            return
        self.balance -= amount
        other_account.balance += amount
        print(f"Transaction Successfull! \nAmount Successfully transfered from {self.name} -> {other_account.name}")
        print(f"Current Balance is ${other_account.balance}")

    def apply_interest(self):
        interest = self.balance * Banking.interest
        self.balance += interest
        Banking.total_balance += interest
        print(f"Interest of {interest:.2f} added to {self.name}'s Account Successfully!! \nAvailable Balance is ${self.balance}")

    def display_details(self):
        print("Account Details")
        print(f"Account Holder:{self.name}")
        print(f"Account HOlder's Current Balance:${self.balance:.2f}")
        print(f"Interest Rate:{Banking.interest*100}%")

    @classmethod
    def bank_summary(cls):
        print(f"Bank Name:{cls.bank_name}")
        print(f"Total Accounts:{cls.total_accounts}")
        print(f"Total Balance:{cls.total_balance}")
        print(f"Interest Rate:{cls.interest*100}%")

Account_1 = Banking("Nishwa",100000)
Account_2 = Banking("Ragul", 200000)
Account_3 = Banking("Pandiyan")

Account_1.deposit(50000)
Account_2.deposit(50000)

Account_1.withdraw(100000)
Account_2.withdraw(100000)

Account_1.transfer(Account_3,25000)
Account_2.transfer(Account_3,50000)

Account_1.apply_interest()
Account_2.apply_interest()
Account_3.apply_interest()

Account_1.display_details()
Account_2.display_details()
Account_3.display_details()

Banking.bank_summary()