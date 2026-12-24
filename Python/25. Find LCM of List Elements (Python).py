l=list(map(int,input().split()))
h=max(l)
k=h
while True:
    c=0
    for i in l:
        if h%i==0:
            c+=1
    if c==len(l):
        print(h)
        break
    h+=k