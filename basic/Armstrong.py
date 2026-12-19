n = int(input("Enter number: "))

original = n
sum = 0

while n > 0:
    rem = n % 10
    sum = sum + rem ** 3
    n = n // 10

if original == sum:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
