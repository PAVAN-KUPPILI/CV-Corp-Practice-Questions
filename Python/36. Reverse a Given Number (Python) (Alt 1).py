x=int(input())
if x<=0:
    print("InValid Input")
else:
    t=x
    rev=0
    while t>0:
        r=t%10
        rev= rev*10+r
        t//=10
    print(rev)