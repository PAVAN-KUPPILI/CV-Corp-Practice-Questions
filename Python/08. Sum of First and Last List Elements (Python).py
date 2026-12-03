l=list(map(int,input().split()))
if len(l)<2:
    print("Elements should be grater than one")
else:
    print(l[0]+l[-1])