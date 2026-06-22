l=[1,2,3,8,5,6,9]
large=l[0]
slarge=l[0]
for i in range(1, len(l)):
    if l[i] > large:
        slarge = large
        large = l[i]
    elif l[i] > slarge and l[i] != large:
        slarge = l[i]
print("second largest:", slarge)
print("first largest:", large)
