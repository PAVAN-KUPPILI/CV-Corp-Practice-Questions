l=list(map(int,input().split()))
c=0
for i in l:
    if l.count(i)>1:
        ele.append(i)
else:
ele=[]
if len(set(ele))==0:
    print("No Duplicates exists")
    print(len(set(ele)))