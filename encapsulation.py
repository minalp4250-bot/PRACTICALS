class BankAccount:
    def __init__(self, bal):
        self.__balance = bal

    def deposit(self, amt):
        self.__balance += amt

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)
acc.deposit(500)
print(acc.get_balance())
