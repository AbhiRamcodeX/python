# break, continue, pass

# break: stop the loop
for i in range(1, 20):
    if i * i > 50:
        print("Stopped at", i)
        break

# continue: skip this iteration
print("Odd numbers:", end=" ")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

# pass: placeholder that does nothing
for i in range(3):
    if i == 1:
        pass            # TODO: add logic later
    print("i =", i)

# for-else: else runs only when no break happened
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break
    else:
        return True
    return False

print("\nPrimes up to 30:", [n for n in range(1, 31) if is_prime(n)])
