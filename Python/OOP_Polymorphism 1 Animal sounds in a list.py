class Animal:
    def make_sound(self):
        print("sound")
class Dog(Animal):
    def make_sound(self):
        print("bark")
class Cat(Animal):
    def make_sound(self):
        print("grawling")
class Cow(Animal):
    def make_sound(self):
        print("mooing")
dog=Dog()
cat=Cat()
cow=Cow()
l=[dog,cat,cow]
for i in l:
    i.make_sound()