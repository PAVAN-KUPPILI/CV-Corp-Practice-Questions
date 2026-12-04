l=list(map(int,input().split()))
if len(l)<5:
    print("Invalid Inputs")
else:
    #print(*l[::-1])
    for i in range(len(l)-1,-1,-1):
        print(l[i],end=" ")