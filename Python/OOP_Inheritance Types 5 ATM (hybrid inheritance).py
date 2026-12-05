    def services(self):
        print("Union bank Services")
class ATM(SBI,Kotak,Union):
    def menu(self):
        print("AVilable Banks:-")
    def transaction(self):
        print(f"{1}. SBI")
        print(f"{2}. Kotack")
        print(f"{3}. Union")
        self.menu()
        bank=int(input())
        amount=float(input("enter amount to be deposited:--"))
        self.deposit(amount)
        self.check_balance()
        if bank==1:
            SBI.services(self)
class Union(RBI):
        print(" Kotak bank Services")
    def services(self):
class Kotak(RBI):
        print("SBI bank services")
    def services(self):
class SBI(RBI):
        print(self.balance)
    def check_balance(self):
        self.balance+=amount
    def deposit(self,amount):
        self.balance=balance
    def __init__(self,balance):
class RBI: