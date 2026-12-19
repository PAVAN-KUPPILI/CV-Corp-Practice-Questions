l=list(map(int,input().split()))
c=[]
for i in l:
    cnt=l.count(i)
    c.append(cnt)
for i in range(len(l)):
    print(f"{l[i]} -> {c[i]}")