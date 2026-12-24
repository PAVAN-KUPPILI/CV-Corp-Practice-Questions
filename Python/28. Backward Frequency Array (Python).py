l=list(map(int,input().split()))
for i in range(len(l)-1,-1,-1):
l2=[]
    l2.append(c)
    c=l.count(l[i])
    l.pop()
#print(l2)
for i in range(len(l1)-1,-1,-1):
l1=[]
    l1.append(l[i])
    print(l1[i],"->",l2[i])