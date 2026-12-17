# Create a generator function using yield and access values using next()
def my_numbers():
     yield 1
     yield 2
     yield 3
     yield 4
     yield 5

result = my_numbers()

print(next(result))
print(next(result))
print(next(result))


# Generate even numbers from 2 to 10 using yield
def even_numbers():
    for i in range(2, 11, 2):
        yield i


# Generate only positive numbers from a list using yield
def positive_numbers():
    lis=[10, -5, 20, -3, 30, 0, 40]
    for i in lis:
        if i > 0:
            yield i
        
result = positive_numbers()

for num in result:
    print(num)


# Create a generator expression to generate squares of numbers
numbers = (i**2 for i in range(1, 6))

result= numbers
print(next(result))
print(next(result))

for i in result:
    print(i)
