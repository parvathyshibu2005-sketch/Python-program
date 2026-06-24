l=[1,2,1,3,2,3,1,5,6]
d={}
for i in l:
    d[i]=d.get(i,0)+1
lfreq=0
sfreq=0
num1=0
num2=0
for i in d:
    if d[i]>lfreq:
        sfreq=lfreq
        num2=num1
        lfreq=d[i]
        num1=i
    elif d[i]>sfreq and d[i]!=lfreq:
        sfreq=d[i]
        num2=i
print(d)
print(num1,"is the most frequent number and it occurs",lfreq,"times")
print(num2,"is the second most frequent number and it occurs",sfreq,"times")