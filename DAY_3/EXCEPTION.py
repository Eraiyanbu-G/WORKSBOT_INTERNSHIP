# Handle ZeroDivisionError and ValueError using try-except-else-finally
try:
    a = int(input("Enter the 1st number: "))
    b = int(input("Enter the 2nd number: "))

    c = a / b

except ZeroDivisionError:
    print("Can't divide by zero!")

except ValueError:
    print("Please enter valid numbers!")

else:
    print(f"Result: {c}")

finally:
    print("Completed")


# Raise a ValueError to validate a person's age
age = int(input("enter the age: "))
try:
    if age <18:
        raise ValueError("You must be 18 or older")
except ValueError:
    print("You are age is too low")

else:
    print("You are eligible")

finally:
    print("Verification completed")


# Create a calculator using exception handling
a=int(input("Enter the number: "))
b=int(input("Enter the number: "))
op=input("Enter the operation: ")
try:
    if op=="+":
        c=a+b
    elif op=="-":
        c=a-b
    elif op=="*":
        c=a*b
    elif op=="/":
        c=a/b
    else:
        raise ValueError("Invalid operation")
except ZeroDivisionError:
    print("Divisible by zero is not true")
else:
    print("Result: {c}")
finally:
    print("Calculator Closed")


# Create a custom exception to handle insufficient bank balance
class InsufficientBalanceError(Exception):
    pass

ab=5000
try:
    withdraw=int(input("Enter the amount: "))
    if withdraw > ab:
        raise InsufficientBalanceError("Insufficient Balance")
except InsufficientBalanceError as e:
    print(e)
except ValueError:
    print("Invalid")
else:
    rm=ab-withdraw
    print(rm)
    print("Amount Withdrwan")
finally:
    print("Transaction Completed")
