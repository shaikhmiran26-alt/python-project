class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print("Deposit amount is successful")
        print("Total balance is: ", self.balance)
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdraw amount successful")
            print("Remaining balance:", self.balance)

        else:
            print("Insufficient balance")
          
class SBI(Bank):
    pass

name = input("Enter a account holder name: ")
balance = int(input("Enter a balance: "))

acc = SBI(name, balance)

amount = int(input("Enter deposit amount: "))
acc.deposit(amount)
amount = int(input("Enter withdraw amount: "))
acc.withdraw(amount)
        
