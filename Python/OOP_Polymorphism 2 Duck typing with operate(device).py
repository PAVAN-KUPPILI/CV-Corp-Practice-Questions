class Car:
    def start(self):
        print("start")
class Computer:
    def start(self):
        print("start computer")
class WashingMachine:
    def start(self):
        print("Start Washing")
    
def operate(device):
    device.start()
car=Car()
comp=Computer()
wash=WashingMachine()
operate(car)
operate(comp)
operate(wash)