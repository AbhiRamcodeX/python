# Arithmetic operators

a, b = 17, 5

print("a + b  =", a + b)     # addition
print("a - b  =", a - b)     # subtraction
print("a * b  =", a * b)     # multiplication
print("a / b  =", a / b)     # true division
print("a // b =", a // b)    # floor division
print("a % b  =", a % b)     # remainder
print("a ** b =", a ** b)    # power

# Floor division and modulus with negatives
print("\n-17 // 5 =", -17 // 5)
print("-17 % 5  =", -17 % 5)

# Practical: split seconds into h:m:s
total_seconds = 5025
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60
print(f"\n{total_seconds} seconds = {hours}h {minutes}m {seconds}s")
