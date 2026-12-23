l=list(map(int,input().split()))
ele=int(input())
c=0
for i in range(len(l)):
    for j in range(i,len(l)):
        sm=0
        for k in range(i,j+1):
            sm+=l[k]
        l2=[]
            l2.append(l[k])
        if sm==ele and len(l2)!=1:
            print(f"{s} ")
        
            s=" ".join(map(str,l2))
        
            c+=1
if c==0:
    print("No Sub Arrays Found")