x=int(input())
if x<=0:
    print("Invalid Input")
else:
    for i in range(1,x+1):
        print(" "*(x*2-i),end="")
        for j in range(1,i+1):
            print("*",end=" ")
        print()
    for i in range(1,x+1):
        print(" "*(x-i),end="")
        print("* "*i,end="")
        print("  "*(x-i),end="")
        print("* "*i)