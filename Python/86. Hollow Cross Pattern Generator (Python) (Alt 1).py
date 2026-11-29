import math
x=int(input())
if x<=0:
    print("Invalid Input")
else:
    c=math.ceil(x/2)
    for i in range(1,x+1):
        for j in range(1,x+1):
            print("*" if (x%2==1 and  (i==c or j==c)) or (x%2==0 and (i==c+1 or j==c
            +1 or j==c or i==c)) else " ",end=" ")
        print()