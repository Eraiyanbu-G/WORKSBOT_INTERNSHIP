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
