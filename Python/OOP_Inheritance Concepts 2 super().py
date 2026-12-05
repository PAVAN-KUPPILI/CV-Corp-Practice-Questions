class A:
    def show(self):
        print("A")
class B(A):
    def show(self):
obj=B()
obj.show()
        super().show()
        print("B")