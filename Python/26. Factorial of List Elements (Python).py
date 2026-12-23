l=list(map(int,input().split()))
l1=[]
    pro=1
    for j in range(1,abs(i)+1):
        pro*=j
for i in l:
    l1.append(pro)
print(*l1)