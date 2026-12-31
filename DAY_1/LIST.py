# Scenario: Create a program to manage student marks.

# Requirements:
# 1. Get marks of 5 subjects from the user.
# 2. Store all marks in a list.
# 3. Calculate total and average.
# 4. Find the highest and lowest marks.
# 5. Count how many subjects the student passed (35 or above).
# 6. Sort the marks in ascending order.
# 7. Remove duplicate marks.
# 8. Display the final list.
s1 = int(input("Enter mark 1: "))
s2 = int(input("Enter mark 2: "))
s3 = int(input("Enter mark 3: "))
s4 = int(input("Enter mark 4: "))
s5 = int(input("Enter mark 5: "))

l1 = [s1, s2, s3, s4, s5]

total = sum(l1)
avg = total / len(l1)
mx = max(l1)
mn = min(l1)

passed = sum(1 for mark in l1 if mark >= 35)

l1.sort()

print(f"Total: {total}")
print(f"Average: {avg}")
print(f"Max: {mx}")
print(f"Min: {mn}")
print(f"Passed Subjects: {passed}")
print(f"Sorted Marks: {l1}")

unique_marks = list(set(l1))
print(f"Unique Marks: {unique_marks}")

# Analyse student marks using a list
marks = [85, 45, 32, 90, 67, 25, 78, 95]

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

passed = 0
failed = 0

for mark in marks:
    if mark >= 35:
        passed += 1
    else:
        failed += 1

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Passed:", passed)
print("Failed:", failed)
print("Sorted Marks:", sorted(marks, reverse=True))


# Analyse student marks using a list
marks = [85, 45, 32, 90, 67, 25, 78, 95]

passed = 0
failed = 0

for mark in marks:
    if mark >= 35:
        passed += 1
    else:
        failed += 1

print("Total:", sum(marks))
print("Average:", sum(marks) / len(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Passed:", passed)
print("Failed:", failed)


# Manage shopping cart items using list operations
cart = ["Laptop", "Mouse", "Keyboard"]

cart.append("Monitor")
cart.insert(1, "Headphones")
cart[0] = "Gaming Laptop"
cart.remove("Mouse")
cart.pop()

print("Final Cart:", cart)
print("Total Items:", len(cart))


# Remove duplicates and find the second-largest number
numbers = [85, 45, 90, 85, 67, 90, 95, 45]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

unique.sort(reverse=True)

print("Unique Numbers:", unique)
print("Largest:", unique[0])
print("Second Largest:", unique[1])


# Separate even and odd numbers from a list
numbers = [10, 15, 20, 25, 30, 35, 40, 45]

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even Numbers:", even)
print("Odd Numbers:", odd)

print("Even Count:", len(even))
print("Odd Count:", len(odd))

print("Even Sum:", sum(even))
print("Odd Sum:", sum(odd))