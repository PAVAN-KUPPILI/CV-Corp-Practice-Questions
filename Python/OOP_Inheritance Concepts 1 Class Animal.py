class Animal:
    def sound(self):
        print("Animal sound")
class Dog(Animal):
    def sound(self):
        print("Dog Sound")
obj=Dog()
obj.sound()
obj2=Animal()
obj2.sound()
input()       