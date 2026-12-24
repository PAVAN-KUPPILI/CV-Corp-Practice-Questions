l=list(map(int,input().split()))
for i in l:
    if l.count(i)==1:
ele=[]
        ele.append(i)
if len(ele)==0:
    print("No Uniques in the Array")
else:
    print(min(ele))
        