n=int(input("Enter a number: "))
c=0
d=0
while n>0:
    d=n%10
    c=c+1
    n=n//10
print("count:", c)