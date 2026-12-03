l=list(map(int,input().split()))
val=int(input())
if val in l:
    print(l.count(val))
else:
    print("No Element Found")