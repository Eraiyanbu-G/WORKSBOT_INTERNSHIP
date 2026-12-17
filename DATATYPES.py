# Build a Python program to manage student records, analyze marks, identify unique subjects, and generate performance reports.
# Requirements
# 1. Store student names and marks using a list.
# 2. Store each student's permanent basic details (name, roll number, department) using a tuple.
# 3. Use a set to identify unique subjects and common subjects studied by students.
# 4. Use a dictionary to store each student's complete record, including their marks and average.

students = {
    101: {
        "details": ("Arun", 21, "CSE"),
        "subjects": ["Python", "SQL", "Java"],
        "marks": [85, 90, 75]
    },
    102: {
        "details": ("Bala", 22, "CSE"),
        "subjects": ["Python", "SQL", "HTML"],
        "marks": [78, 88, 92]
    },
    103: {
        "details": ("Charan", 21, "IT"),
        "subjects": ["Python", "Java", "HTML"],
        "marks": [95, 80, 85]
    }
}

# 1. Display all student records
print("STUDENT RECORDS")

for roll_no, data in students.items():
    print("\nRoll Number:", roll_no)
    print("Details:", data["details"])
    print("Subjects:", data["subjects"])
    print("Marks:", data["marks"])

# 2. Calculate total and average marks
print("\nSTUDENT PERFORMANCE")

for roll_no, data in students.items():
    marks = data["marks"]

    total = sum(marks)
    average = total / len(marks)

    data["total"] = total
    data["average"] = average

    print(data["details"][0], "Total:", total, "Average:", average)

# 3. Find unique subjects using sets
all_subjects = set()

for data in students.values():
    all_subjects.update(data["subjects"])

print("\nUNIQUE SUBJECTS:")
print(all_subjects)

# 4. Find common subjects between students
student1_subjects = set(students[101]["subjects"])
student2_subjects = set(students[102]["subjects"])

common_subjects = student1_subjects.intersection(student2_subjects)

print("\nCOMMON SUBJECTS:")
print(common_subjects)

# 5. Find the topper
topper = max(students, key=lambda roll: students[roll]["average"])

print("\nTOPPER:")
print("Name:", students[topper]["details"][0])
print("Average:", students[topper]["average"])

# 6. Add a new student
students[104] = {
    "details": ("David", 22, "CSE"),
    "subjects": ["Python", "SQL", "HTML"],
    "marks": [88, 91, 86]
}

print("\nNEW STUDENT ADDED")

# 7. Update student marks
students[104]["marks"][0] = 95

print("\nUPDATED MARKS:")
print(students[104]["marks"])

# 8. Remove a student
students.pop(103)

print("\nAFTER REMOVING STUDENT:")
print(students.keys())