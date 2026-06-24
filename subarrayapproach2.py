arr=[1,7,3,2,8,7,3,2]
k=3
wsum=sum(arr[:k])
msum=wsum
for i in range(k,len(arr)):
    wsum=wsum-arr[i-k]+arr[i]
    if wsum>msum:
        msum=wsum
print(msum)