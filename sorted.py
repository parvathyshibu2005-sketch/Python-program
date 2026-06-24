l = [1,2,3,4,6,7,5]

c = 0
for i in range(1, len(l)):
    if l[i] < l[i - 1]:
        c += 1
        break

if c == 0:
    print("Sorted")
else:
    print("Not Sorted")