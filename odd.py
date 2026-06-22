l = [1, 2, 2, 3, 3, 3, 4]
l1 = []
for i in l:
    if l.count(i) % 2 != 0 and i not in l1:
        l1.append(i)
print(l1)