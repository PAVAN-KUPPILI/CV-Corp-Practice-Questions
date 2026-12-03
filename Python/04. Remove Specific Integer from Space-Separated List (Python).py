l=list(map(int,input().split()))
index=int(input())
if index in l:
    r=[ i for i in l if i!=index]
    print(*r)
else:
    print("No element Found")