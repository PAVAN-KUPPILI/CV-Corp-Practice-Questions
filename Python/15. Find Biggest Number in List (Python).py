l=list(map(int,input().split()))
mx=l[0]
for i in l:
    if i>mx:
        mx=i
print(mx)