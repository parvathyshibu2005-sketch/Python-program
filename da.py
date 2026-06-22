l=[3,6,2,1,5,7,8,12,11,9]
even=[]
odd=[]
for i in l:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
    even.sort(reverse=True)
    odd.sort()  
print(even+odd)
