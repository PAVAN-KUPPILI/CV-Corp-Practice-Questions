class MathOps:
    @staticmethod
    def add(a,b):
        return a+b
class AdvancedOps(MathOps):
    pass
print(AdvancedOps.add(2,5))