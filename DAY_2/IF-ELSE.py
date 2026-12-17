# Check whether a number is divisible by both 3 and 5
a=int(input("Enter the number: "))
if a%3==0 and a%5==0:
    print("divisible by 3 and 5")
else:
    print("not divisible by 3 and 5")


# Check whether a number is even or odd using if-else statements
b=int(input("Enter the number: "))
if b%2==0:
    print("even")
else:
    print("odd")


# Create a simple calculator using if-elif-else statements
age=int(input("Enter the age: "))
c=int(input("enter the 1st number: "))
d=int(input("enter the 2nd number: "))
e=input("enter the operation: (add/sub/mul/div)")
if e=="add":
    print(c+d)
elif e=="sub":
    print(c-d)
elif e=="mul":
    print(c*d)
elif e=="div":
    print(c/d)
else:
    print("invalid")


# Check student eligibility based on percentage and collect personal details
score=int(input("enter the percentage :"))
if score>70:
    name=input("enter your name: ")
    dept=input("enter your dept: ")
    loc=input("enter the department: ")
    print("you are eligible")

else:
    print("you are not eligible")


# Check scholarship eligibility and loan eligibility using nested if-else statements
age=int(input("enter the age: "))
salary=int(input("enter the salary: "))
if age<=25 or salary>=20000:
    print("you are eligible for scholarship")
    loan=int(input("enter the loan amount: "))
    if(loan<=50000):
        print("you are eligible for loan")
    else:
        print("max amt is 50000")

else:
    print("you are not eligible for scolarship")
