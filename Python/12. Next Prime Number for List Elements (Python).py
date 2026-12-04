l=list(map(int,input().split()))
l2=[]
for i in l:
    st=abs(i)+1
    while True:
        fc=0
        for j in range(1,st+1):
            if st%j==0:
                fc+=1
        if fc==2:
            l2.append(st)
        st+=1
print(*l2)
            break