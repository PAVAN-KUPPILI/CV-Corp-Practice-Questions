def gen(nu):
    while num>0:
        yield num%10
    num=nu
        num//=10
d=gen(1123)
for i in d:
    print(i)