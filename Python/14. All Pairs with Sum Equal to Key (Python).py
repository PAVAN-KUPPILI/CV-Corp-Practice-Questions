l=list(map(int,input().split()))
key=int(input())
if key<=0:
    print("Invalid Key Value")
else:
    for i in range(len(l)):
        for j in range(i+1,len(l)):
            if l[i]+l[j]==key:
                print(f"{l[i]} {l[j]}")
    c=0
                c+=1
    if c==0:
        print("No Pairs Found")