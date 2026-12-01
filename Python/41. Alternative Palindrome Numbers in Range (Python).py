n=int(input())
m=int(input())
if n<0 or m<0:
    print("InvAlid InPUts")
else:
    l=[]
    c=0
    for i in range(n,m+1):
        t=i
        rev=0
        while t>0:
            r=t%10
            rev=rev*10+r
            t//=10
        
        if rev==i:
            c+=1
            if c%2==1:
                l.append(i)
            
    if len(l)==0:
        print("No Palindrome Values")
    else:
        print(f"{s}.")
        s=", ".join(map(str,l))
    