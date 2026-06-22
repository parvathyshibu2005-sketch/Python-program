l=[2,3,4,5,6,7,1,8]
l.sort()
l2=[]
for i in l:
    if i%2==0:
        l2.insert(0, i)
    else:
        l2.append(i)
print(l2)