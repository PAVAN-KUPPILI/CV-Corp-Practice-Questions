l=list(map(int,input().split()))
n=int(input())
t=False
for i in l:
    if i==n:
        t=True
        break
if t:
    print("Found")
else:
    print("Not Found")
    