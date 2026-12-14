# Comparison and logical operators

x, y = 12, 20

print("x == y :", x == y)
print("x != y :", x != y)
print("x > y  :", x > y)
print("x <= y :", x <= y)

# Chained comparison
print("5 < x < 15 :", 5 < x < 15)

# Logical operators
age = 22
has_id = True
print("\nCan enter (age>=18 and has_id):", age >= 18 and has_id)
print("Student or senior (age<25 or age>60):", age < 25 or age > 60)
print("not has_id:", not has_id)

# Short-circuit behaviour
print("\n0 and 5   ->", 0 and 5)
print("3 and 5   ->", 3 and 5)
print("0 or 'hi' ->", 0 or "hi")
print("'a' or 'b'->", "a" or "b")
