# Bitwise operators

a = 12   # 1100
b = 10   # 1010

print(f"a = {a:04b}, b = {b:04b}\n")
print(f"a & b  = {a & b:04b}  ({a & b})")     # AND
print(f"a | b  = {a | b:04b}  ({a | b})")     # OR
print(f"a ^ b  = {a ^ b:04b}  ({a ^ b})")     # XOR
print(f"~a     = {~a}")                       # NOT
print(f"a << 2 = {a << 2:b}  ({a << 2})")     # left shift  (multiply by 4)
print(f"a >> 2 = {a >> 2:b}  ({a >> 2})")     # right shift (divide by 4)

# Practical: check even or odd using AND
for n in (7, 10, 15, 22):
    print(n, "is", "odd" if n & 1 else "even")

# Practical: swap two numbers using XOR
p, q = 5, 9
p ^= q
q ^= p
p ^= q
print("\nAfter swap:", p, q)
