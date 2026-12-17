numbers = [5, 10, 15, 20, 25]
a=iter(numbers)
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))

# - Create an iterator class that generates numbers from 1 to 5
class MyNumbers:

    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num > 5:
            raise StopIteration

        current = self.num
        self.num += 1
        return current


numbers = MyNumbers()

for i in numbers:
    print(i)