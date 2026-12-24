# public attribute
class student:
    def __init__(self, name):
        self.name=name
        
Student=student("aman")
print(Student.name)

# protected-like attributes
class employee:
    def __init__(self):
        self._salary=30000
        
Employee=employee()
print(Employee._salary)

# private-like attribute
class Bankaccount:
    def __init__(self, balance):
        self.__balance=balance
    
    def show_balance(self):
        print(self.__balance)
        
account=Bankaccount(5000)
account.show_balance()

# encapsulation using method
class Bankaccount:
    def __init__(self, balance):
        self.__balance=balance
        
    def deposit(self, amount):
        if amount>0:
            self.__balance+=amount
            print("deposit successful")
        else:
            print("invalid deposit")
            
    def withdraw(self, amount):
        if amount<=0:
            print("invalid withdrawal")
        elif amount>self.__balance:
            print("insufficient withdrawal")
        else:
            self.__balance-=amount
            print("withdrawal successful")
            
    def check_balance(self):
        print("Current balance:", self.__balance)
        
account=Bankaccount(10000)

account.deposit(5000)
account.withdraw(7000)
account.check_balance()

# getters and setters
class student:
    def __init__(self, marks):
        self.__marks=marks
        
    def get_marks(self):
        return self.__marks
    
    def set_marks(self, marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            print("invalid marks")
            
Student=student(80)
print(Student.get_marks())
Student.set_marks(95)
print(Student.get_marks())
Student.set_marks(101)

#using @ property
class student:
    def __init__(self, marks):
        self.__marks=marks
        
    @property
    def marks(self):
        return self.__marks
    
    @marks.setter
    def marks(self, value):
        if 0<=value<=100:
            self.__marks=value
        else:
            raise ValueError("marks must be between 0 and 100")
        
Student=student(75)
print(Student.marks)
Student.marks=90
print(Student.marks)


#  abstraction using abstract methods
from abc import ABC, abstractmethod
class shape(ABC):
    
    @abstractmethod
    def calculate_area(self):
        pass
    
class circle(shape):
    def __init__(self, radius):
        self.radius=radius
        
    def calculate_area(self):
        return 3.14 * self.radius * self.radius
    
class rectangle(shape):
    def __init__(self, length , width):
        self.length=length
        self.width=width
        
    def calculate_area(self):
        return self.length * self.width
    
circle1=circle(5)
rectangle1=rectangle(20, 5)

print("circle area:", circle1.calculate_area())
print("rectangle area:", rectangle1.calculate_area())
        
   

