
# Assign a function to a variable and call it using the variable
def welcome():
    print("Welcome to Python!")

a = welcome

a()


# Pass a function as an argument to another function
def addition():
   a=10+20
   print(a)

def execute(func):
    func()

execute(addition)


# Return an inner function from an outer function
def outer():
    def inner():
        print("Python Decorators")
    return inner

a=outer()
a()


# Create a decorator manually and execute a function with additional statements
def greet():
    print("Hello, Welcome!")

def decorator(func):
    def wrapper():
        print("Starting...")
        func()
        print("Finished!!")

    return wrapper

result = decorator(greet)
result()


# Apply a decorator using the @decorator syntax
def decorator(func):
    def wrapper():
        print("Before Execution")
        func()
        print("After Execution")
    return wrapper

@decorator
def display():
    print("Learning Python Decorators")

display()


# Create a decorator that accepts arguments and returns a result
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Calculating...")

        result = func(*args, **kwargs)

        print("Calculation completed")

        return result

    return wrapper


@decorator
def mul(a, b):
    c = a * b
    return c


result = mul(5, 4)
print("Result:", result)


# Preserve the original function metadata using functools.wraps
from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting calculation...")

        result = func(*args, **kwargs)

        print("Calculation finished!")
        return result

    return wrapper


@decorator
def square(a):
    c = a ** 2
    return c


result = square(5)
print("Square:", result)
