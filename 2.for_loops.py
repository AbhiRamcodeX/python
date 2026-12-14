# for loops

# range()
for i in range(1, 6):
    print(i, end=" ")
print()

for i in range(10, 0, -3):
    print(i, end=" ")
print("\n")

# Looping through a string and a list
for ch in "Python":
    print(ch, end="-")
print()

fruits = ["apple", "banana", "mango"]
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

# Multiplication table
n = 7
print(f"\nTable of {n}")
for i in range(1, 11):
    print(f"{n} x {i:2} = {n * i}")

# Factorial and sum of digits
fact = 1
for i in range(1, 7):
    fact *= i
print("\n6! =", fact)

digit_sum = 0
for d in str(98765):
    digit_sum += int(d)
print("Sum of digits of 98765 =", digit_sum)
