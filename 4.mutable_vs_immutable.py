# Mutable (list, dict, set) vs Immutable (int, str, tuple)

# Immutable: a new object is created on change
s = "hello"
print("Before:", s, id(s))
s = s + " world"
print("After :", s, id(s))      # different id

# Mutable: same object is changed in place
lst = [1, 2, 3]
print("\nBefore:", lst, id(lst))
lst.append(4)
print("After :", lst, id(lst))  # same id

# Tuples cannot be changed
t = (1, 2, 3)
try:
    t[0] = 99
except TypeError as e:
    print("\nTuple error:", e)

# Copy gotcha with mutable objects
a = [1, 2, 3]
b = a            # same object
c = a.copy()     # new object
a.append(100)
print("\na =", a)
print("b =", b, "(changed, same object)")
print("c =", c, "(unchanged, real copy)")
