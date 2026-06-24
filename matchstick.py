matchsticks = [6, 2, 5, 5, 4, 5, 6, 3, 7, 6]

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = a + b
count = 0

while result > 0:

    digit = result % 10
    count += matchsticks[digit]
    result = result // 10

print("Total matchsticks needed:", count)