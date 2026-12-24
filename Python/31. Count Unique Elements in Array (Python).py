l=list(map(int,input().split()))
c=0
for i in l:
    if l.count(i)==1:
        c+=1
if c==0:
    print("No Unique Elements")
else:
    print(c)