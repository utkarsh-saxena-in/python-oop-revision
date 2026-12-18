#  CREATE A CLASS WITH 2 ATTRIBUTES- Balance & Account No. CREATE METHODS OF WITHDRAWAL, DEPOSIT AND CHECK THE BALANCE OF THE ACCOUNT

class Account:
    
    
    def __init__(self,balance,account_no):
        self.balance = balance
        self.account_no= account_no
    
    
    def withdraw(self,amount):
        if amount>self.balance:
            print("Low Balance! Please Try Again")
        self.balance -=amount
        print(f"Amount Debited From Account Number {self.account_no}: {amount}")
    
    
    def deposit(self,amount1):
        self.balance+=amount1
        print(f"Amount Credited To Account Number {self.account_no}: {amount1}")
    
    
    def status(self):
        print(f"Balance In Account Number {self.account_no}: {self.balance}")


account1 = Account(10000, 9736)

account1.withdraw(6000)

account1.deposit(4000)

account1.status()