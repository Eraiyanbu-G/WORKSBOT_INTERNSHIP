"""
class Animal:
    def sound(self):
        print("animal makes sound")

class Dog(Animal):
    def sound(self):
        print("dog barks")

class Bird(Animal):
    def sound(self):
        print("bird slang")

D1=Dog()
D1.sound()

B1=Bird()
B1.sound()


class Shape:
    def area(self):
        return 0
class Rectangle(Shape):
    def area(self,l,b):
        print(f"area of rectangle: ", l*b)
a1=Rectangle()
a1.area(5,4)



class Person():
    def __init__(self,name):
        self.name=name

class Student(Person):
    def __init__(self,name,grade):
        super().__init__(name)
        self.grade=grade

    def display(self):
        print(self.name)
        print(self.grade)

obj1=Student("ANBU","g")
obj1.display()
"""


class Employee():
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

class Manager(Employee):
    def __init__(self,name,salary,dept):
        super().__init__(name,salary)
        self.dept=dept

    def manager(self):
        print(self.name, self.salary, self.dept)

obj1=Manager("anbu",20000,"CSE")
obj1.manager()

        

    
        




