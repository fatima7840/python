# object state and behaviour
class fan:
    def turn_on(self):
        self.status="ON"
        print("fan is on")
    def turn_off(self):
        self.status="OFF"
        print("fan is off")
    def show_status(self):
        print("current status:", self.status)    

fan1=fan()
fan1.turn_on()
fan1.show_status()

fan1.turn_off()
fan1.show_status()  

# the type() function with object
class student:
    pass
student1=student()
print(type(student1))
print(type(10))
print(type("python"))
print(type([1, 2, 3]))

# the isinstance() function
class student:
    pass

student1=student()
print(isinstance(student1, student)) 
print(isinstance(10, float))
print(isinstance("python", str))  

# object identity
class student:
    pass

student1=student()
student2=student()
print(id(student1))
print(id(student2))
print(student1 is student2)

# comparing objects
class student:
    pass
student1=student()
student2=student1
print(student1 is student2)

# instance methods
class student:
    def display(self):
        print("student information")
student1=student()
student1.display() 

# class methods
class student:
    school="Abc school"
    @classmethod
    def show_school(cls):
        print("school:", cls.school)
student.show_school()   

# static methods
class calculator:
    @staticmethod
    def add(a,b):
        return a+b
print(calculator.add(10, 65))

# procedural programming
def calculate_area(length, width):
    return length*width
area=calculate_area(10, 5) 
print("Area:", area) 

# oop programming
class Rectangle:
    def calculate_area(self, length, width):
        return length*width
    
rectangle=Rectangle()
area=rectangle.calculate_area(10, 5)
print("Area:", area) 

# practical programs
# program1: student information
class student:
    def display(self):
        print("name:", self.name)
        print("age:", self.age) 
        print("course:", self.course)
        
student1=student()
student1.name="fatima"
student1.age=19
student1.course="data science"

student1.display()  

# program2: employee information
class employee:
    def display(self):
        print(" employee name:",self.name )
        print("employee id:", self.id)
        print("salary:", self.salary)  
employee1=employee()
employee1.name="amit"
employee1.id=102
employee1.salary=35000

employee1.display()

# program3: rectangle area
class Rectangle:
    def calculate_area(Self, length, width):
        return length*width
rectangle=Rectangle()
area=rectangle.calculate_area(20, 10)
print("area:", area)

# program4: bank account
class bankaccount:
    def show_balance(self):
        print("Account holder:", self.name)
        print("balance:", self.balance)
    def deposit(self, amount):
        self.balance+=amount
        print("deposit successful!")
        
account1=bankaccount()
account1.name="amit"
account1.balance=5000

account1.show_balance()
account1.deposit(3500)
account1.show_balance()  

# program5: mobile phone
class mobile:
    def show_details(self):
        print("brand:",self.brand)
        print("model:",self.model)
        print("Price:",self.price)
    def make_call(self, number):
        print("calling:", number)   

mobile1=mobile()
mobile1.brand="apple"
mobile1.model=" iphone 18"
mobile1.price=200000
mobile1.show_details()
mobile1.make_call("2567890235")

# program6: multiple objects
class product:
    def display(self):
        print("product:",self.name)
        print("price:", self.price)
        
product1=product()
product1.name="keyboard"
product1.price=1200

product2=product()
product2.name="mouse"
product2.price=500

product3=product()        
product3.name="monitor"
product3.price=12000

product1.display()
product2.display()
product3.display()

#program7: temperature converter
class Temperatureconverter:
    def celcius_to_fahrenheit(self, celcius):
        return (celcius*9/5)+32
    def fahrenheit_to_celcius(self, fahrenheit):
        return (fahrenheit-32)*5/9

converter=Temperatureconverter()
print("faherenheit:", converter.celcius_to_fahrenheit(25))    
print("celcius:",converter.fahrenheit_to_celcius(98.6))                 
        
                

            

           