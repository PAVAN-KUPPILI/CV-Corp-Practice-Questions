def gen(srt):
    for i in srt:
        if i.isdigit():
            yield i
d=gen("1qw3fe2")
for i in d:
    print(i)