# Lists: ordered, mutable, allow duplicates

nums = [40, 10, 30, 20, 50]

nums.append(60)
nums.insert(1, 15)
nums.extend([70, 80])
print("After adding :", nums)

nums.remove(30)
popped = nums.pop()
print("After removing:", nums, "| popped:", popped)

# Sorting and reversing
print("Sorted  :", sorted(nums))
print("Reverse :", sorted(nums, reverse=True))

# Slicing
print("\nFirst three :", nums[:3])
print("Last two    :", nums[-2:])
print("Every 2nd   :", nums[::2])
print("Reversed    :", nums[::-1])

# List comprehension
squares = [x ** 2 for x in range(1, 8)]
evens = [x for x in range(20) if x % 2 == 0]
print("\nSquares:", squares)
print("Evens  :", evens)

# Useful built-ins
print("\nmax, min, sum, len =", max(nums), min(nums), sum(nums), len(nums))

# Second largest without sort()
data = [12, 45, 7, 89, 34, 89, 23]
second = sorted(set(data))[-2]
print("Second largest:", second)

# Nested list (matrix)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nTranspose:", [list(row) for row in zip(*matrix)])
