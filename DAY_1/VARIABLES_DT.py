# Problem 1: Student Performance Calculator
# Write a program that accepts a student's name and marks in five subjects.
# Requirements:
# - Calculate total marks.
# - Calculate average marks.
# - Calculate percentage (each subject is out of 100).
# - Display the student's name, total, average and percentage.
# - Display whether the student passed or failed (minimum 35 in every subject).

name=input("Enter the name: ")
s1=int(input("S1 mark: "))
s2=int(input("S2 mark: "))
s3=int(input("S3 mark: "))
s4=int(input("S4 mark: "))
s5=int(input("S5 mark: "))

total=s1+s2+s3+s4+s5
avg=total/5
percentage=(total/500)*100

print(f"Name: {name}")
print(f"Total: {total}")
print(f"Avg: {avg}")
print(f"Percentage: {percentage}")
if s1>=35 and s2>=35 and s3>=35 and s4>=35 and s5>=35:
    print("pass")
else:
    print("fail")

# Problem 2: Employee Salary Calculator
# Write a program that accepts an employee's name and basic salary.
# Calculate:
# - HRA = 20% of basic salary.
# - DA = 10% of basic salary.
# - PF = 12% of basic salary.
# - Gross salary = Basic + HRA + DA.
# - Net salary = Gross salary - PF.
# Display all salary details with appropriate data types.    

name = input("enter the name: ")
bs = int(input("enter the basic salary: "))

hra=0.2*bs
da=0.1*bs
pf=0.12*bs
gross=bs+hra+da
net=gross-pf

print(f"name: {name}")
print(f"bs: {bs}")
print(f"hra: {hra}")
print(f"da: {da}")
print(f"pf: {pf}")
print(f"gross: {gross}")
print(f"net: {net}")