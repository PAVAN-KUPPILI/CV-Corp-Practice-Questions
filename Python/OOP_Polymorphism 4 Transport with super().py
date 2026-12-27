class Transport:
    def move(self):
        print("move = transport")
class Bus(Transport):
    def move(self):
        print("move bus")
class Bike(Transport):
    def move(self):
        super().move()
bus=Bus()
bike=Bike()
bus.move()
bike.move()
        print("move bike")
        super().move()