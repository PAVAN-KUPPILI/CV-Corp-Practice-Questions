l=list(map(int,input().split()))
index=int(input())
val=int(input())
l.insert(index,val)
for i in l:
    print(i)