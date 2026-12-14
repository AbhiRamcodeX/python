# Tuples: ordered, immutable

point = (10, 20)
single = (5,)            # note the comma
empty = ()
print(point, single, empty)

# Indexing and slicing
t = (1, 2, 3, 4, 5, 6)
print(t[0], t[-1], t[1:4])

# Unpacking
x, y = point
print("x =", x, "y =", y)

first, *middle, last = t
print(first, middle, last)

# Methods
data = (3, 7, 3, 9, 3, 1)
print("count of 3:", data.count(3))
print("index of 9:", data.index(9))

# Swap using tuple packing
a, b = 5, 10
a, b = b, a
print("a, b =", a, b)

# Function returning multiple values
def min_max(values):
    return min(values), max(values)

lo, hi = min_max(data)
print("min =", lo, "max =", hi)

# Tuples as dictionary keys
locations = {(17.68, 83.21): "Visakhapatnam", (28.61, 77.20): "Delhi"}
print(locations[(17.68, 83.21)])
