l=list(map(int,input().split()))
def val():
    mx=l[0]
    for i in l:
        if i>mx:
            mx=i
    
    return mx
def rm(x):
mx=val()
rm(mx)
rm(mx)
    c=l.count(x)
    for i in range(c):
        l.remove(mx)
  
mx=val()
print(val())