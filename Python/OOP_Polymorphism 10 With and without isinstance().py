class UPI:
    def pay(self,amount):
        print(f"{amount} paid by UPI")
class Card:
    def pay(self,amount):
        print(f"{amount} paid by Card")
class Cash:
    def pay(self,amount):
        print(f"{amount} paid by Cash")
upi=UPI()
cash=Cash()
card=Card()
l=[upi,cash,card]
for i in l:
    i.pay(100)
for i in l:
    if isinstance(i, UPI):
        i.pay(10000)
    elif isinstance(i, Card):
        i.pay(20000)
    elif isinstance(i, Cash):
        i.pay(500)
    else:
        print("Invalid Type")