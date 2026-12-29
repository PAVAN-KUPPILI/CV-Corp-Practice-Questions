l=list(map(int,input().split()))
n=int(input())
if n<1 or n>len(l):
    print("Invalid Input")
else:
    for i in range(len(l)):
       
        for j in range(i+1,len(l)):
            if l[i]>l[j]:
                l[i],l[j]=l[j],l[i]
    
    print(l[len(l)-n])