# Create a list of squares using list comprehension
numbers = [1, 2, 3, 4, 5]

result = [n ** 2 for n in numbers]

print(result)


# Filter and print even numbers using list comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = [n for n in numbers if n % 2 == 0]

print(result)


# Filter numbers greater than 3 and multiply them by 2
numbers = [1, 2, 3, 4, 5, 6]

result = [n * 2 for n in numbers if n > 3]

print(result)


# Check each number and create a list of Even and Odd labels
numbers = [1, 2, 3, 4, 5]

result = ["Even" if n % 2 == 0 else "Odd" for n in numbers]

print(result)


# Filter and store passing marks using list comprehension
marks = [85, 45, 32, 90, 67, 25, 78, 95]

passed = [mark for mark in marks if mark >= 35]

print(passed)


# Create a set of unique even numbers using set comprehension
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]

result = {n for n in numbers if n % 2 == 0}

print(result)


# Create a dictionary of even numbers and their squares
numbers = [1, 2, 3, 4, 5, 6]

result = {n: n ** 2 for n in numbers if n % 2 == 0}

print(result)


# Create a dictionary of odd numbers and their squares
numbers = [1, 2, 3, 4, 5, 6]

result = {n: n ** 2 for n in numbers if n % 2 != 0}

print(result)


# Extract even numbers from a nested list using nested comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = [
    num
    for row in matrix
    for num in row
    if num % 2 == 0
]

print(result)


# Generate squares using a generator expression and access values using next()
numbers = (n ** 2 for n in range(1, 6))

print(next(numbers))
print(next(numbers))
print(next(numbers))

for num in numbers:
    print(num)