# Write your code here
def Kotak_bank():
    username="user"
    password="123"
    bal=1000
    def login():
        if username=="user" and password=="123":
    def deposit():
        nonlocal bal
    def withdraw():
        if bal<5000:
            print("Login sucessfull")
        else:
            print("Failed")
            print("Insufficient funds")
        else:
        nonlocal bal
            bal-=5000
            print(f"Balance after withdrawl: {bal}")
        bal+=1000
        print(f"Balance after deposit:{bal}")
        withdraw()
        deposit()
    
    login()
Kotak_bank()