x,y=int(input()),int(input())
if x<=0 or y<=0:
    print("Invalid Inputs")
else:
    for i in range(1,x+1):
        for j in range(1,y+1):
            print("*" if i==1 or i==x or j==1 or j==y else " ",
            end=" ")
               
        print()