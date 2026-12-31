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


# Analyse employee salaries using a tuple
salaries = (25000, 30000, 45000, 30000, 50000, 35000)

total = sum(salaries)
average = total / len(salaries)
highest = max(salaries)
lowest = min(salaries)

count = salaries.count(30000)
position = salaries.index(highest)

print("Total Salary:", total)
print("Average Salary:", average)
print("Highest Salary:", highest)
print("Lowest Salary:", lowest)
print("Employees earning 30000:", count)
print("Highest Salary Index:", position)


# Analyse employee salaries using a tuple
salaries = (25000, 30000, 45000, 30000, 50000, 35000)

print("Total:", sum(salaries))
print("Average:", sum(salaries) / len(salaries))
print("Highest:", max(salaries))
print("Lowest:", min(salaries))

print("Count of 30000:", salaries.count(30000))
print("Highest Salary Index:", salaries.index(max(salaries)))


# Unpack student details from a tuple
student = ("Anbu", 101, "CSE", 85)

name, roll_no, department, marks = student

print("Name:", name)
print("Roll Number:", roll_no)
print("Department:", department)
print("Marks:", marks)

if marks >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")


# Analyse weekly temperatures using tuple slicing
temperatures = (30, 32, 29, 35, 33, 31, 28)

print("First Three Days:", temperatures[:3])
print("Last Three Days:", temperatures[-3:])
print("Reversed Readings:", temperatures[::-1])

print("Highest:", max(temperatures))
print("Lowest:", min(temperatures))
print("Average:", sum(temperatures) / len(temperatures))


# Process employee records using nested tuples
employees = (
    ("Arun", "IT", 35000),
    ("Anbu", "IT", 45000),
    ("Priya", "HR", 28000),
    ("Divya", "Finance", 50000)
)

total = 0

for name, department, salary in employees:
    total += salary

    if salary > 30000:
        print(name, department, salary)

print("Total Salary:", total)
print("Average Salary:", total / len(employees))