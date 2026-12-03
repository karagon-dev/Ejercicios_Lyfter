class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit_money(self, amount):
        if amount <= 0:
            print("No puede depositar montos menores a 1")
        else: self.balance += amount
        
    def withdraw_money(self, amount):
        if self.balance < amount:
            print("Insuficiente saldo. Intente un monto menor.")
        else: self.balance -= amount

class SavingsAccount(BankAccount):
    def __init__(self, min_balance, balance):
        super().__init__(balance)
        self.min_balance = min_balance

    def withdraw_money(self, amount):
        try:
            if (self.balance - amount) < self.min_balance:
                raise InsufficientFunds(self.min_balance)
            elif self.amount <= 0:
                print("No puede retirar montos menores a 1")
            else: self.balance -= amount
        except InsufficientFunds as error:
            print(error)

class InsufficientFunds(Exception):
    def __init__(self, min_balance):
        super().__init__(f"No puede mantener un saldo menor que el mínimo: {min_balance}. \n Intente un monto menor.")