# Print the multiplication table of 2
for i in range(1,11):
    print("2*",i,"=",i*2)

# Print all numbers between two user-given numbers
a=int(input("enter the 1st number"))
b=int(input("enter the 2nd number"))
for i in range(a+1,b):
    print(i)

# Print even numbers from 1 to 10
for i in range(1,11):
    if i%2==0:
        print(i)

# Count odd numbers from 1 to 10
a=0
for i in range(1,11):
    if i%2!=0:
        a=a+1
print(a)

# Count numbers divisible by both 3 and 5
count=0
for i in range(1,100):
    if  i%3==0 and i%5==0:
        count=count+1
print(count)

# Find the sum of numbers from 1 to 5
a=0
for i in range(1,6):
    a=a+i
print(a)

# Get 10 numbers from the user and calculate their sum
a=0
for i in range(1,11):
    n=int(input("Enter the number: "))
    a=a+n
print(a)

# Get 5 numbers from the user and store them in a list
a=[]
for i in range(5):
    n=int(input())
    a.append(n)
print(a)

# Find the sum of all elements in a list
sum=0
for i in a:
    sum=sum+i
print(sum)

# Find the sum of numbers from 1 to the nth term
n=int(input("enter the nth term"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)

# Print numbers from 1 to 5 along with their cubes
for i in range(1,5+1):
    print("the number is: ",str(i),"and the cube is: ",str(i*i*i))

# Print 3 days for each of 2 weeks
for i in range(1,3):
    print("week: ",i)
    for j in range(1,4):
        print("  day: ",j)

# Print an increasing star pattern
for i in range(1,6):
    print()
    for j in range(1,i+1):
        print("*",end="" )

# Print a decreasing star pattern
for i in range(1,6):
    print()
    for j in range(1,6-i):
        print("*",end="")

# Print an increasing number pattern
for i in range(1,6):
    print()
    for j in range(1,i+1):
        print(j,end="")
