class Vehicle:
    def __init__(self, brand, speed):
        self.brand=brand
        self.speed=speed
    def show_vehicle(self):
        print(self.brand)
        print(self.speed)

class Bike(Vehicle):
    def __init__(self, brand, speed, mileage):
       super().__init__(brand, speed)
       self.mileage=mileage
    def display(self):
       self.show_vehicle()
       print(self.mileage)

result=Bike("HONDA", 234, 35)
result.display()


class Person:
    name = "anbu"

class Employee(Person):
    salary = 25000

class Skills:
    language = "PYTHON"

class Developer(Employee, Skills):
    def display(self):
        print(self.name)
        print(self.salary)
        print(self.language)

result=Developer()
result.display()