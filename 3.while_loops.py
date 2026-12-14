# while loops

# Countdown
count = 5
while count > 0:
    print(count, end=" ")
    count -= 1
print("Liftoff!")

# Reverse a number
num = 12345
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print("Reversed:", rev)

# Armstrong number check
n = 153
temp, total = n, 0
while temp > 0:
    total += (temp % 10) ** 3
    temp //= 10
print(n, "is Armstrong" if total == n else "is not Armstrong")

# Collatz sequence
x = 6
steps = [x]
while x != 1:
    x = x // 2 if x % 2 == 0 else 3 * x + 1
    steps.append(x)
print("Collatz:", steps)

# while-else: else runs if loop was not broken
i = 0
while i < 3:
    i += 1
else:
    print("Loop finished normally")
