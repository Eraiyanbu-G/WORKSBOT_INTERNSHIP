class Student:
    def __init__(self, marks):
         self.__marks  =marks
    def set_marks(self,mark):
         if mark >= 0 and mark <= 100:
            self.__marks=mark
    def get_marks(self):
        return self.__marks

obj1=Student(40)
obj1.set_marks(50)

print(obj1.get_marks())



class BankAccount:
    def __init__(self, balance):
        self.__balance=balance

    def deposit(self, amount):
        if amount > 0:
            self.amount=amount
            self.__balance+=amount

    def withdraw(self, amount):
        if self.__balance > amount:
            self.__balance -=amount
            return self.__balance

    def get_balance(self):
        return self.__balance

obj1=BankAccount(5000)
obj1.deposit(2000)
obj1.withdraw(1000)
print(obj1.get_balance())