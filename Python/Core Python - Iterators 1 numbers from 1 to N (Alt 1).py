class Demo:
    def __init__(self,x):
        self.x=x
        self.num=0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num<self.x:
            self.num+=1
            return self.num
        raise StopIteration
obj=Demo(5)
for i in obj:
    print(i)
    
        