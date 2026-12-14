# Checking types and converting between them

items = [10, 3.5, "Python", True, None, [1, 2], (3, 4), {5, 6}, {"a": 1}]

for item in items:
    print(f"{str(item):10} -> {type(item).__name__}")

# isinstance() is the better way to check a type
x = 100
print("\nIs x an int?  ", isinstance(x, int))
print("Is x a float? ", isinstance(x, float))
print("int or float? ", isinstance(x, (int, float)))

# Casting examples
print("\nint('123') + 7 =", int("123") + 7)
print("str(99) + '!'  =", str(99) + "!")
print("list('abc')    =", list("abc"))
print("tuple([1,2,3]) =", tuple([1, 2, 3]))
print("set([1,1,2,2]) =", set([1, 1, 2, 2]))

# Casting can fail
try:
    int("hello")
except ValueError as e:
    print("\nError:", e)
