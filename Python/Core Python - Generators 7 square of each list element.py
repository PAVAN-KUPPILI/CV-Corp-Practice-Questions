def gen(l):
    for i in l:
        yield i**2
g=gen([1,2,3,4,5,6])
for i in g:
    print(i)