
# Create a Laptop class with attributes and methods, and create multiple objects
class laptop:
    price=0
    processor=""
    ram=""
    def gaming(self):
        print("gaming work")
    def office(selfs):
        print("office work")

hp=laptop()
loq=laptop()

hp.price=20000
hp.processor="intel i5"
hp.ram="16gb"

loq.price=40000
loq.processor="ryzen"
loq.ram="32gb"

print(hp.price)
print(hp.processor)
print(hp.ram)
hp.office()
print(loq.price)
print(loq.processor)
print(loq.ram)
loq.gaming()


# Create a Student class using a default constructor and display student details
class student:
    def __init__(self):
        self.name=""
        self.regno=0
    def display(self):
        print(self.name)
        print(self.regno)

access=student()
access.name="anbu"
access.regno=4034
access.display()


# Create a Fruit class using a parameterized constructor to initialize its color
class fruit:
    def __init__(self,a):
        self.color=a

apple=fruit("red")
print(apple.color)


# Create a Teacher class using a parameterized constructor and display multiple teacher details
class teacher:
    def __init__(self,a,b):
        self.name=a
        self.age=b
    def display(self):
        print(self.name)
        print(self.age)
        
t1=teacher("anu",21)
t2=teacher("anbu",21)
t1.display()
t2.display()


# Create a Calculator class using a constructor and perform arithmetic operations
class calci:
    def __init__(self,c,d):
        self.a=c
        self.b=d
    def add(self):
        print(f"Add: ",self.a+self.b)
    def sub(self):
        print(f"Sub: ",self.a-self.b)
    def mul(self):
        print(f"Mul: ",self.a*self.b)
    def div(self):
        print(f"Div: ",self.a/self.b)

c=int(input("enter the 1st number"))
d=int(input("enter the 1st number"))
result=calci(c,d)

result.add()
result.sub()
result.mul()
result.div()


class Car:
    Brand="AUDI"
    Model="X4"
    Year=2018
    def display(self):
        print(self.Brand)
        print(self.Model)
        print(self.Year)

bmw=Car()
benz=Car()

bmw.Brand="BMW"
bmw.Model="M6"
bmw.Year=2021
bmw.display()
benz.display()



class Bank:
    name = "IOB"
    branch = "salem south"
    location = "salem"
    def display(self):
        print(self.name)
        print(self.branch)
        print(self.location)

ind=Bank()
uoi=Bank()
und=Bank()

ind.name="IND"
ind.branch="SOUTH"
ind.location="SALEM"

und.name="UND"
und.branch="NORTH"
und.location="SALEM"
und.display()



class mobile:
    def __init__(self, name, brand, price):
        self.name=name
        self.model=brand
        self.price=price

    def display(self):
        print(self.name)
        print(self.model)
        print(self.price)

iq=mobile("IQ","5 PRO",70000)
moto=mobile("MOTO","G54",15000)
iq.display()
moto.display()