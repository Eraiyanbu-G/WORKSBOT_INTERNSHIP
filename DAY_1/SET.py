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