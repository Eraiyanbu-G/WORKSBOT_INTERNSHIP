#  Course Enrollment Management
# You are managing students enrolled in two courses: Python and SQL.
# Your tasks
# 1. Display all students enrolled in either course (Union).
# 2. Display students enrolled in both courses (Intersection).
# 3. Display students enrolled only in Python.
# 4. Display students enrolled only in SQL.
# 5. Display students enrolled in exactly one course (Symmetric Difference).
# 6. Add "Gokul" to Python students.
# 7. Remove "Frank" from SQL students.
# 8. Display both updated sets.

python_students = {"Arun", "Bala", "Charan", "David"}
sql_students = {"Bala", "David", "Edward", "Frank"}

either=python_students.union(sql_students)
both=python_students.intersection(sql_students)
python=python_students - sql_students
sql=sql_students - python_students
only_one=python_students ^ sql_students
python_students.add("Gokul")
sql_students.discard("Frank")

print(either, both, python, sql, only_one)
print(python_students)
print(sql_students)

# Analyse student course registrations using sets
python = {"Arun", "Anbu", "Priya", "Kumar"}
ml = {"Anbu", "Priya", "Divya", "Dinesh"}

both = python.intersection(ml)
all_students = python.union(ml)
only_python = python.difference(ml)
only_ml = ml.difference(python)
either_one = python.symmetric_difference(ml)

print("Both Courses:", both)
print("All Students:", all_students)
print("Only Python:", only_python)
print("Only ML:", only_ml)
print("Exactly One Course:", either_one)
print("Total Unique Students:", len(all_students))


# Remove duplicate customer IDs using a set
customers = [101, 102, 103, 101, 104, 102, 105, 103]

unique = set(customers)

print("Unique Customers:", unique)
print("Total Entries:", len(customers))
print("Unique Count:", len(unique))
print("Duplicate Entries:", len(customers) - len(unique))


# Compare student registrations using set operations
python = {"Arun", "Anbu", "Priya", "Kumar"}
ml = {"Anbu", "Priya", "Divya", "Dinesh"}

print("Both Courses:", python.intersection(ml))
print("All Students:", python.union(ml))
print("Only Python:", python.difference(ml))
print("Only ML:", ml.difference(python))
print("Exactly One Course:", python.symmetric_difference(ml))


# Manage employee skills using set methods
skills = {"Python", "HTML", "CSS"}

skills.add("SQL")
skills.update(["FastAPI", "Git", "JavaScript"])
skills.remove("CSS")
skills.discard("Java")

print("Updated Skills:", skills)
print("Total Skills:", len(skills))
print("Python Available:", "Python" in skills)


# Check job eligibility using subset and superset
required = {"Python", "SQL", "FastAPI"}

candidate = {"Python", "SQL", "HTML", "Git"}

if required.issubset(candidate):
    print("Eligible")
else:
    print("Not Eligible")

print("Matching Skills:", required.intersection(candidate))
print("Missing Skills:", required.difference(candidate))
print("Additional Skills:", candidate.difference(required))

print("Has All Required Skills:", candidate.issuperset(required))