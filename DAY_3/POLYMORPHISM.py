class Employee:
    def calculate_salary(self):
         salary = 25000
         print(salary)

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        fixed_salary = 30000
        print(fixed_salary)

class PartTimeEmployee(Employee):
    def calculate_salary(self, hr, hw):
         salary = hr*hw
         print(salary)

FTE = FullTimeEmployee()
PTE = PartTimeEmployee()

FTE.calculate_salary()
PTE.calculate_salary(250, 5)


class PDF:
    def read(self):
        print("Reading PDF file")

class Word:
    def read(self):
        print("Reading Word Document")

def read_document(obj):
    obj.read()

obj1=PDF()
obj2=Word()
read_document(obj1)
read_document(obj2)