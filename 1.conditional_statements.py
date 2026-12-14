# if / elif / else

marks = 78

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "Fail"
print(f"Marks: {marks}, Grade: {grade}")

# Ternary expression
num = 7
print(num, "is", "even" if num % 2 == 0 else "odd")

# Leap year check
year = 2028
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

# Largest of three numbers
a, b, c = 14, 56, 33
largest = a if a >= b and a >= c else (b if b >= c else c)
print("Largest of", a, b, c, "is", largest)

# match-case (Python 3.10+)
day = 3
match day:
    case 1: print("Monday")
    case 2: print("Tuesday")
    case 3: print("Wednesday")
    case _: print("Other day")
