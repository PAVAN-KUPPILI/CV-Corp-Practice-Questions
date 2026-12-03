l=list(map(int,input().split()))
sm=0
c=0
for i in l:
    if i%2==1:
        sm+=i
        c+=1
if c==0:
    print("No Odd Numbers")
else:
    print(f"{sm/c:.2f}")