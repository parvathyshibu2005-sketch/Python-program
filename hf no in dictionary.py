l=[1,2,1,3,2,3,1,5,6]
d={}
for i in l:
    d[i]=d.get(i,0)+1
mfreq=0
num=0
for i in d:
    if d[i]>mfreq:
        mfreq=d[i]
        num=i
print(num,"is the most frequent number and it occurs",mfreq,"times")