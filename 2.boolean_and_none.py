# Boolean and NoneType

is_student = True
has_job = False
print(is_student, has_job, type(is_student))

# Booleans are integers internally
print("True + True =", True + True)
print("True * 10   =", True * 10)

# Truthy and falsy values
values = [0, 1, -5, 0.0, "", "hello", [], [1, 2], None]
for v in values:
    print(f"{v!r:10} -> {bool(v)}")

# None means 'no value'
result = None
print("result is None:", result is None)
print("Type of None  :", type(result))
