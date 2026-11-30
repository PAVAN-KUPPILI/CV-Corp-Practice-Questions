def gen(st):
    for i in range(len(st)-1,-1,-1):
        yield st[i]
g=gen("lkjhgfdsa")
for i in g:
    print(i)