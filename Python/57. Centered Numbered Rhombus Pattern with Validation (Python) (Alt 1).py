n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        print(" "*(n-i) if n<=9 else "  "*(n-i),end="")
        for j in range(1,i+1):
            if n<=9:
                print(i,end=" ")
            else:
                if i<=9:
                    print(end=" ")
                print(i,end="  ")
        print()
    for i in range(n-1,0,-1):
        if n<=9:
            print(" "*(n-i),end="")
        else:
            print("  "*(n-i),end="")
        for j in range(1,i+1):
            if n<=9:
                print(i,end=" ")
            else:
                if i<=9:
                    print(end=" ")
                print(i,end="  ")
        print()