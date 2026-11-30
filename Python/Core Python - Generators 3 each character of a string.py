def gen(strr):
    for i in strr:
        yield i
g=gen("lkjhgs")
for i in g:
    print(i)