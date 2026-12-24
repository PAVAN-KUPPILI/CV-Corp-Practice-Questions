l=list(map(int,input().split()))
low=min(l)
c=0
while c<4:
    if low not in l:
        c+=1
        print(low,end=" ")
    low+=1
    