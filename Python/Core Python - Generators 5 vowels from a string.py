def gen(st):
    vow="aeiou"
    for i in st:
        if i.lower() in vow:
            yield i
g=gen("aersq")
for i in g:
    print(i)