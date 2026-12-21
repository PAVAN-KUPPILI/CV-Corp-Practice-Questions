def claude():
    def signup():
        if username is None and password is None:
            username=input("Create username:")
            password=input("create passwoard:")
            print("Signup successful")
        else:
            print("Already signed up") 
        login()
    
    def login():
        usrname=input("Enter username:")
        pas=input("Enter password:")
        if usrname==username and pas==password:
            mainpage()
        else:
            print("Login failed")
    
    def mainpage():
        print("Welcomw to main page")
claude()
    
    
    signup()
        nonlocal username, password
    username=None
    password=None