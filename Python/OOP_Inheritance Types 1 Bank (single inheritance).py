class Bank:
    def __init__(self,balance):
        self.balance=balance
    
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance  -= amount
        else:
            print("Insufficient balance")
    def check_balance(self):
        print(self.balance)
class User(Bank):
    def __init__(self,name,balance):
        self.name=name
    
    
        super().__init__(balance)
    
    def display(self):
        print(self.name)
obj=User("pavan",500)
obj.deposit(200)
obj.display()
obj.withdraw(250)
obj.withdraw(10000)
obj.check_balance()