class wallet():
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def transaction(self, amount):
        self.balance += amount
        return self.balance
    def summary(self):
        print(self.owner, self.balance)