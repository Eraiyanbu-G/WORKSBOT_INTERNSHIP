# Scenario: Create a Python program to manage employee records using tuples.
# Requirements
# 1. Create employee records containing:
#    - Employee ID
#    - Employee Name
#    - Department
#    - Salary
# 2. Store multiple employee records in a list of tuples.
# 3. Display all employee details.
# 4. Find the employee with the highest salary.
# 5. Count how many employees belong to the "Python" department.
# 6. Search for an employee using their ID.
# 7. Extract all employee names into a separate tuple.

employees = [
    (101, "Arun", "Python", 25000),
    (102, "Bala", "Java", 30000),
    (103, "Charan", "Python", 35000),
    (104, "David", "Testing", 28000),
    (105, "Edward", "Python", 40000)
]

mx = max(employees, key=lambda emp: emp[3])

a = 0
for i in employees:
    if i[2] == "Python":
        a = a+ 1

names = tuple(emp[1] for emp in employees)

emp_1 = None
for emp in employees:
    if emp[0] == 101:
        emp_1 = emp
        break

print("Employees Details:", employees)
print("Python Department Count:", a)
print("Employee 101:", emp_1)
print("Highest Salary:", mx)
print("Employee Names:", names)
