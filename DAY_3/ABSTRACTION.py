from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def area(self, r):
        area=3.14*(r**2)
        print(area)

class Rectangle(Shape):
    def area(self, l, b):
        area=l*b
        print(area)

cir=Circle()
rec=Rectangle()

cir.area(5)
rec.area(4, 8)


from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
     def start(self):
         print("CAR STARTED")
     def stop(self):
         print("CAR STOPPED")
    
class Bike(Vehicle):
     def start(self):
         print("BIKE STARTED")
     def stop(self):
         print("BIKE STOPPED")

cr=Car()
bk=Bike()

cr.start()
cr.stop()
bk.start()
bk.stop()