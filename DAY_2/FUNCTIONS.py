# Create a calculator using functions to perform arithmetic operations
a=int(input("enter a value: "))
b=int(input("enter a value: "))
def add():
    print(f"A=",a+b)
def sub():
    print(f"S=",a-b)
def mul():
    print(f"M=",a*b)
def div():
    print(f"D=",a/b)

print(a)
print(b)
add()
sub()
mul()
div()


# Check whether a number is even or odd using a function
def evenorod(n):
    if n%2==0:
        print("EVEN")
    else:
        print("ODD")

n=int(input("enter the number: "))
evenorod(n)


# Print all numbers within a given range using a function
def findrange(a,b):
    for i in range(a,b+1):
        print(i)

a=int(input("Enter a value: "))
b=int(input("Enter a value: "))
findrange(a,b)


# Validate a username and password using a function and return True or False
u_name="ANBU"
u_pass="2345"

uname=input("USER_NAME: ")
upass=input("USER_PASS: ")

def validation(uname,upass):
    if u_name==uname and u_pass==upass:
        return True
    else:
        return False

result=validation(uname,upass)
print(result)


# Add two numbers using a function and multiply the result by a third number
def add(a,b):
    return a+b

a=int(input("ENTER A: "))
b=int(input("ENTER B: "))
c=int(input("ENTER C: "))
print(a,b,c)

d=add(a,b)
print(f"a+b=",d)
total=d*c
print(f"(a+b)*c=",total)
