n=int(input("enter a no:"))
square = n*n
d = len(str(n))
right = square%(10**d)
left = square//(10**d)
if left+right == n:
    print("Is keprekar")
else:
    print("not a keprekar")
