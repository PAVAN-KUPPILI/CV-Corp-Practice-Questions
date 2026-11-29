x=int(input())
if x<=0:
    print("Invalid Input")
else:
    for i in range(x,0,-1):
        print(" "*(x-i),end="")
        for j in range(1,i+1):
            print("*" if i==x or j==1 or j==i else 
            " ",end=" ")
        print()
    for i in range(2,x+1):
        print(" "*(x-i),end="")
        for j in range(1,i+1):
            print("*" if i==x or j==i or j==1 else 
            " ",end=" ")
        print()