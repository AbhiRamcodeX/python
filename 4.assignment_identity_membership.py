# Assignment, identity and membership operators

# Assignment operators
n = 10
n += 5;  print("n += 5  ->", n)
n -= 3;  print("n -= 3  ->", n)
n *= 2;  print("n *= 2  ->", n)
n //= 5; print("n //= 5 ->", n)
n **= 3; print("n **= 3 ->", n)

# Walrus operator (:=) assigns inside an expression
data = [4, 8, 15, 16, 23, 42]
if (size := len(data)) > 5:
    print("\nList is long, size =", size)

# Identity operators: is, is not
a = [1, 2]
b = [1, 2]
c = a
print("\na == b :", a == b)    # same values
print("a is b :", a is b)      # different objects
print("a is c :", a is c)      # same object

# Membership operators: in, not in
print("\n'py' in 'python'    :", "py" in "python")
print("3 in [1, 2, 3]       :", 3 in [1, 2, 3])
print("'x' not in 'python'  :", "x" not in "python")
print("'name' in {'name':1} :", "name" in {"name": 1})
