# instance attributes
class students:
    pass

student1=students()
student1.name="fatima"
student1.age=19
student1.marks=90

print(student1.name)
print(student1.age)
print(student1.marks)

student2=students()
student2.name="marya"
student2.age="20"
student2.marks="92"

print(student2.name)
print(student2.age)
print(student2.marks)

# class attributes
class student():
    school_name="ABC public school"
    
student1=student()
student2=student()
print(student1.school_name)
print(student2.school_name) 

# methods functions inside a class
class student():
    def display(self):
        print("welcome to python oop!")
student1=student()
student1.display() 

class car:
    def start(self):
        print("car started")
    def stop(self):
        print("car stopped")
        
car1=car()
car1.start()
car1.stop()            
 
 # understanding self             
class student():
    def display(self):
        print("student object:", self)

student1=student()
student2=student()
student1.display()
student2.display()

# accessing object attributes using self
class student():
    def display(Self):
        print("name:", Self.name)
        print("marks:", Self.marks)

student1=student()
student1.name="fatima"
student1.marks=75
student1.display() 


class student():
    def display(self):
        print("name:", self.name)

student1=student()
student1.name="fatima"
student2=student()
student2.name="anjali"
student1.display()
student2.display() 

# methods with parameters
class calculator():
    def add(self, num1, num2):
        result=num1+num2
        print("addition:", result)
        
calc=calculator()
calc.add(30, 50)
calc.add(45, 90)        

# method returning a value       
class calculator():
    def multiply(self, num1, num2):
        return num1* num2

calc=calculator()
result=calc.multiply(5,4) 
print("multiplication:", result)       
                      
              
                     

           