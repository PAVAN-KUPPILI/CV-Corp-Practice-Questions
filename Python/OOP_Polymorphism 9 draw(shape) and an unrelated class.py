class Circle:
    def draw(self):
        print("draw circle")
class Square:
    def draw(self):
        print("draw Square")
class Rectangle:
    def draw(self):
        print("draw rectangle")
class Car:
    def draw(self):
        print("draw car")
def draw(shape):
    shape.draw()
circle=Circle()
rectangle=Rectangle()
square=Square()
car=Car()
for i in l:
l=[car,circle,rectangle,square]
    draw(i)