# Print numbers from 1 to 5 using a while loop
i = 1

while i <= 5:
    print(i)
    i = i + 1


# Print numbers from 10 to 1 in descending order
i=10
while i>0:
    print(i)
    i=i-1


# Calculate the factorial of a user-given number
i=int(input("Enter the number: "))
a=1
while i>1:
    a=a*i
    i=i-1   
print(a)


# Calculate the sum of numbers from 1 to 100
i=100
a=0
while i>0:
    a=a+i
    i=i-1
print(a)


# Print the multiplication table of 7
i=1
a=7
while i<11:
    b=a*i
    print(f"7 x {i} = {b}")
    i=i+1


# Count the number of digits in a given number
i = int(input("Enter the number: "))
a = 0

while i > 0:
    a += 1
    i //= 10

print(a)


# Print numbers from 5 to 1 in descending order
i = 5

while i > 0:
    print(i)
    i = i - 1


# Reverse a given number
n = 12345
result = 0

while n > 0:
    digit = n % 10
    result = result * 10 + digit
    n = n // 10

print(result)


# Calculate the sum of digits in a given number
n = 12345
total = 0
while n > 0:
    digit= n%10
    total = total+digit
    n=n//10
print(total)


# Count the even and odd digits in a given number
n = 123456
even = 0
odd = 0

while n > 0:
    digit = n % 10

    if digit % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

    n = n // 10

print("Even digits:", even)
print("Odd digits:", odd)


# Find the largest digit in a given number
n = 58391
largest = 5

while n > 0:
    digit = n % 10

    if digit > largest:
        largest = digit

    n = n // 10

print(largest)


# Find the smallest digit in a given number
n = 58391
smallest = n % 10

while n > 0:
    digit = n % 10

    if digit < smallest:
        smallest = digit

    n = n // 10

print(smallest)


# Check whether a given number is a palindrome
n = int(input("Enter the number: "))

original = n
a = 0

while n > 0:
    digit = n % 10
    a = a * 10 + digit
    n = n // 10

if original == a:
    print("Palindrome")
else:
    print("Not a Palindrome")


# Calculate the factorial of a user-given number
n = int(input("Enter the number: "))
a = 1

while n > 0:
    a = a * n
    n = n - 1

print(a)


# Generate the Fibonacci series using a while loop
a = 0
b = 1
n = 1

while n < 11:
    print(a)
    c = a + b
    a = b
    b = c
    n = n + 1