l=list(map(int,input().split()))
def val():
    mx=l[0]
    for i in l:
        if i>mx:
            mx=i
    return mx
mx=val()
c=l.count(mx)
for i in range(c):
    l.remove(mx)
    
print(val()) 