l=list(map(int,input().split()))
lv=min(l)
for i in range(lv,0,-1):
    for j in l:
    c=0
        if j % i==0:
            c+=1
    
    if c==len(l):
        print(i)
        break