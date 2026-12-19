l=list(map(int,input().split()))
d={}
for i in l:
        d[i]=l.count(i)
    if i not in d.keys():
for i,j in d.items():
    print(f"{i} -> {j}")