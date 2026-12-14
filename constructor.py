class student:
    def display(self):
        print("student name:", self.name)
        
student1=student()
student1.name="amit"
student1.display() 

class student:
    def __init__(self):
        print("student object initialized")
        
student1=student()
student2=student()  

class student:
    def __init__(self):
        self.name="fatima"
        self.age=20
        
    def display(self):
        print("name:",self.name)
        print("age:", self.age) 
        
student1=student()
student1.display()  

# constructor with parameters
class student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def display(self):
        print("name:", self.name) 
        print("age:", self.age) 

student1=student("marya", 20)
student2=student("rahul", 22)
student1.display()
student2.display()

class student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def display(self):
        print("name:", self.name) 
        print("age:", self.age) 

student1=student(20, "marya")
student2=student(22, "rahul")
student1.display()
student2.display()

# default parameters in constructors
class student:
    def __init__(self, name, age=18):
        self.name=name
        self.age=age
    def display(self):
        print("name:", self.name)
        print("age:", self.age) 
        
student1=student("mohan", 22)
student2=student("rohan")
student1.display()
student2.display() 

# multiple default parameters
class employees:
    def __init__(self, name, department="general", salary=20000):
        self.name=name
        self.department=department
        self.salary=salary
        
    def display(self):
        print("name:", self.name)
        print("department:", self.department)
        print("salary:", self.salary)
        
employee1=employees("rohan", "HR", 35000)
employee2=employees("mohan", 30000)
employee3=employees("amit", "It") 
employee1.display()
employee2.display()
employee3.display() 

# positional arguments in constructor
class employee:
     def __init__(self, name, age, salary):
         self.name=name
         self.age=age
         self.salary=salary

employee1=employee("sneha", 23, 30000)
print(employee1.name)
print(employee1.age)
print(employee1.salary)  

# keyword arguments
class employee:
     def __init__(self, name, age, salary):
         self.name=name
         self.age=age
         self.salary=salary
employee1=employee(
    salary=40000,
    name="aman",
    age="21"
)  
print(employee1.name)
print(employee1.age) 
print(employee1.salary) 

# instance attributes
class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
student1=student("fatima", 20)
student2=student("zynah", 22)
print(student1.name, student1.marks)
print(student2.name, student2.marks) 

# updating instance attributes
class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
student1=student("fatima", 80)
print("before:", student1.marks)
student1.marks=90
print("after", student1.marks)                    
                
# adding an attribute after object creation
class student:
    def __init__(self, name):
        self.name=name
        
student1=student("fatima")
student1.city="thane"
print(student1.name)
print(student1.city)                         
                 
                 
                                