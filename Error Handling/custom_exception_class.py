# Withdrawal error handling
class InsufficientFundError(Exception):
    def __init(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw {amount}; balance is {balance}")

balance = 6700

try:
    amount = float(input("Enter your amount: "))
    if amount > balance:
        raise InsufficientFundError(balance, amount)
except InsufficientFundError as e:
    print(e)
else:
    balance -= amount
    print(f"Withdraw successful! Remaining balance: {balance}")

