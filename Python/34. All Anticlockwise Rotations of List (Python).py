l=list(map(int,input().split()))
for i in range(len(l)):
    for j in l:
    k=l.pop(0)
        print(j,end=" ")
    print()
    l.append(k)