# Pattern printing with nested loops

n = 5

print("Right triangle")
for i in range(1, n + 1):
    print("* " * i)

print("\nInverted triangle")
for i in range(n, 0, -1):
    print("* " * i)

print("\nPyramid")
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

print("\nNumber triangle")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print("\nFloyd's triangle")
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

print("\nHollow square")
for i in range(n):
    for j in range(n):
        print("*" if i in (0, n - 1) or j in (0, n - 1) else " ", end=" ")
    print()
