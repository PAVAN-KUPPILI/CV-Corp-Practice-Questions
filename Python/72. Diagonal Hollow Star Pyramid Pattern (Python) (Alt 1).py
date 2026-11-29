x=int(input())
if x<=0:
    print("Invalid Input")
else:
    for i in range(1,x+1):
        print(" "*(2*(x-i)),end="")
        for j in range(1,i+1):
            if j==1 or j==i or i==x:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()