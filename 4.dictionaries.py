# Dictionaries: key-value pairs

student = {"name": "Ravi", "age": 20, "branch": "ECE"}

student["college"] = "ACET"      # add
student["age"] = 21              # update
del student["branch"]            # delete
print(student)

# Safe access
print(student.get("name"))
print(student.get("phone", "not available"))

# Looping
for key, value in student.items():
    print(f"{key:8} : {value}")

print("Keys  :", list(student.keys()))
print("Values:", list(student.values()))

# Word frequency counter
text = "to be or not to be that is the question to be"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print("\nWord count:", freq)

# Sort by value (highest first)
ranked = sorted(freq.items(), key=lambda kv: kv[1], reverse=True)
print("Top 3:", ranked[:3])

# Dictionary comprehension
squares = {n: n ** 2 for n in range(1, 6)}
print("\nSquares:", squares)

# Merge two dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}
print("Merged:", d1 | d2)

# Nested dictionary
marks = {"Ravi": {"maths": 80, "physics": 75}, "Sita": {"maths": 92, "physics": 88}}
for name, subj in marks.items():
    print(name, "average =", sum(subj.values()) / len(subj))
