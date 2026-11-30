def gen(x):
    c=1
    while c<=x:
        yield c
        c+=1
obj=gen(5)
for i in obj:
    print(i)