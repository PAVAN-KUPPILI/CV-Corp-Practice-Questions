l=list(map(int,input().split()))
val=int(input())
if val in l:
    ind=[x for x in range(len(l)) if l[x]==val]
    print(*ind)
else:
    print("No Element Found")