# Sets: unordered, unique elements

s = {1, 2, 3, 3, 2, 1}
print("Duplicates removed:", s)

s.add(10)
s.update([20, 30])
s.discard(2)
print("After changes:", s)

# Set operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
print("\nUnion        :", a | b)
print("Intersection :", a & b)
print("Difference   :", a - b)
print("Symmetric    :", a ^ b)
print("Subset       :", {1, 2} <= a)

# Remove duplicates but keep order
items = [4, 2, 4, 1, 2, 9, 1]
unique = list(dict.fromkeys(items))
print("\nOrdered unique:", unique)

# Common elements of two lists
l1 = ["python", "java", "c", "go"]
l2 = ["rust", "go", "python"]
print("Common:", set(l1) & set(l2))

# Check if a string is a pangram
text = "The quick brown fox jumps over the lazy dog"
print("Pangram:", set("abcdefghijklmnopqrstuvwxyz") <= set(text.lower()))

# frozenset is an immutable set
fs = frozenset([1, 2, 3])
print(fs)
