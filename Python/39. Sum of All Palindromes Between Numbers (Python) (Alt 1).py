x,y=abs(int(input())),abs(int(input()))
a,b=min(x,y),max(x,y)
if x==0 or y==0:
    print("INVALID Inputs")
else:
    sm=0
    for i in range(a+1,b):
        t=i
        rev=0
        while t>0:
            r=t%10
            rev=rev*10+r
            t//=10
        if rev==i:
            sm+=i
    if sm==0:
        print("No Palindrome Values")
    else:
        print(sm)