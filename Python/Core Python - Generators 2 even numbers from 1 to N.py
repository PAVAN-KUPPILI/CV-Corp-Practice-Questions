def gen(n):
    c=1
    while c<=n:
        if c%2==0:
            yield c
        c+=1
obj=gen(10)
for i in obj:
    print(i)