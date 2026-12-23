class ShopWallet():

    def __init__(self, branch_name, balance):
        self.branch_name = branch_name
        self.balance = balance
        self.transaction_count = 0

    def record_transection(self, amount):
        self.balance += amount
        self.transaction_count += 1
        return self.balance

    def summary(self):
        print(
            f"Branches: {self.branch_name} | "
            f"Transactions: {self.transaction_count} | "
            f"Balance: ${self.balance} USD, {self.balance * 4000} Riels"
             )



        
