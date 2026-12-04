class A:
    def display(self):
        print("A")
class B(A):
    def display(self):
        print("B")
class C(B):
    def display(self):
        print("C")
obj=C()
obj.display()
print(C.mro())