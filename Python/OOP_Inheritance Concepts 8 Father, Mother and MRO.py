class Father:
    def skills(self):
        print("asdfg")
class Mother:
    def skills(self):
        print("lkjhg")
class Child(Father,Mother):
    pass
obj=Child()
obj.skills()
print(Child.mro())