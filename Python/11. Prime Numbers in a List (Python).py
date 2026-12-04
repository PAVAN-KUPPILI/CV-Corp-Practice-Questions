l=list(map(int,input().split()))
r=[]
for i in l:
    for j in range(1,i+1):
        if i%j==0:
            fc+=1
    fc=0
    if fc==2:
        r.append(i)
if len(r)==0:
    print("No Prime Numbers")
else:
    print(*r)