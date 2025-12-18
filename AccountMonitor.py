# custom exceptions
class InsufficientBalanceError(Exception):
    pass


class BackAccount:
    def __init__(self, balance = 0):
        self.balance = balance

    def withdraw(self, amount):
        try:
            if self.balance <= amount:
                raise InsufficientBalanceError("Insufficient Balance")

            self.balance -= amount
            print(f"Withdraw of {amount} is successful. the current balance is {self.balance}")


        except InsufficientBalanceError as ie:
            print("Error: ",ie)
            print("Huduma imeshindikana, tafadhali ongeza salio naujaribu tena")

account = BackAccount(500)

account.withdraw(500)
account.withdraw(200)
account.withdraw(600)

print(f"The current account balance is {account.balance} \n")

print("*************Checking with rajiv technique*******************")
# Custom exception
class InsufficientBalanceError(Exception):
    """Raised when withdrawal exceeds balance."""
    pass
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(f"Cannot withdraw {amount}.Balance: {self.balance}")
        self.balance -= amount
        print(f"Withdrawal successful. New balance: {self.balance}")
# Testing
account = BankAccount(1000) 
try:
    account.withdraw(500)
    account.withdraw(600)  # Exceeds balance
except InsufficientBalanceError as ibe:
    print("Transaction failed:", ibe)
