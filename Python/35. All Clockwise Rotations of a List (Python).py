l=list(map(int,input().split()))
for i in range(len(l)):
    for j in l:
        print(j,end=" ")
    print()
    k=l.pop()
    l.insert(0,k)
    