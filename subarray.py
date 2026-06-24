arr=[1,7,3,2,8,7,3,2]
k=3
msum=0
for i in range(0,len(arr)-k):
    sum=0
    for j in range(i,i+k):
        sum+=arr[j]
    if sum>msum:
        msum=sum
print(msum)