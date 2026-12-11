l=list(map(int,input().split()))
t=True
for i in range(len(l)-1):
    if l[i]>l[i+1]:
        t=False
        break
    else:
        t=True
if t:
    print("SORTED")
else:
    print("NOT SORTED")