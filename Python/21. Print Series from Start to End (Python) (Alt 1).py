x,y=int(input()),int(input())
if x<=0 or y<=0:
    print("Invalid Inputs")
else:
    l=[]
    while x<=y:
        l.append(x)
        x+=100
    print(*l,sep=", ")