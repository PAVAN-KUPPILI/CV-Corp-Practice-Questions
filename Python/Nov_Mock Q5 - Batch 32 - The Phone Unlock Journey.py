class Mobile:
    def phone_pin(self):
        pin=int(input("enter pin"))
    def home_screen(self):
        self.apps_menu()
    def apps_menu(self):
        print("Apps menu: WhatsApp, Instagram, chitti")
    def WhatsApp():
        print("whats app opened")
    def instagram(self):
        print("Instagram opened")
    def chitti(self):
        self.instagram()
        if pin==1234:
            self.home_screen()
        else:
            print("Wrong pin")
        print("chitti opened")
obj=Mobile()
        print("Home screen")
obj.phone_pin()