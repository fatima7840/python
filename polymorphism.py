# same function different datatypes
print(len("python"))
print(len([10, 20, 30, 40]))
print(len({"name": "fatima", "age":20})) 

# same operator different behaviour
print(10+20)
print("hello"+ "python")
print([1, 2]+[3, 4])

# method overriding
class Animal:
    def sound(Self):
        print("animals make sound")
        
class dog(Animal):
    def sound(Self):
        print("dog barks")
        
class cat(Animal):
    def sound(self):
        print("cat meows")
        
animal=Animal()
Dog=dog()
Cat=cat()

animal.sound()
Cat.sound()
Dog.sound()

# employee salary
class Employee:
    def calculate_salary(Self):
        return 20000
    
class Manager(Employee):
    def calculate_salary(Self):
        return 50000
    
class Developer(Employee):
    def calculate_salary(Self):
        return 35000
    
employees=[
    Employee(),
    Manager(),
    Developer()
]

for employee in employees:
    print(employee.calculate_salary())
    
# Duck typing
class dog:
    def speak(Self):
        print("dog is barking")
        
class cat:
    def speak(Self):
        print("cat is meowing")
        
class robot:
    def speak(Self):
        print("robot is speaking")
        
def make_speak(obj):
    obj.speak()
    
Dog=dog()
Cat=cat()
Robot=robot()

make_speak(Dog)
make_speak(Cat)
make_speak(Robot)

# method overloading in python
#default arguments 
class calculator:
    def add(self, a, b, c=0):
        return a+b+c

obj=calculator()
print(obj.add(10,20))
print(obj.add(40, 75, 90))

# *args
class calculator:
    def add(self, *numbers):
        return sum(numbers)
    
obj=calculator()
print(obj.add(30, 5))
print(obj.add(75, 9, 24))
print(obj.add(56, 89, 85, 50))
      
# operator overloading
# overloading the + operator
class number:
    def __init__(self, value):
        self.value=value
        
    def __add__(self, other):
        return self.value+other.value
    
n1=number(10)
n2=number(35)
print(n1+n2)

# overloading the - operator
class number:
    def __init__(self, value):
        self.value=value
        
    def __sub__(self, other):
        return self.value-other.value
    
n1=number(35)
n2=number(10)
print(n1-n2)

class number:
    def __init__(self, value):
        self.value=value
        
    def __mul__(self, other):
        return self.value*other.value
    
n1=number(35)
n2=number(10)
print(n1*n2)

# overloading the ==operator
class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        
    def __eq__(self, other):
        return self.marks==other.marks
    
s1=student("aman", 80)
s2=student("amit", 80)
s3=student("rahul", 70)

print(s1==s2)
print(s2==s3)

#overloading the > operator
class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        
    def __gt__(self, other):
        return self.marks>other.marks
    
s1=student("aman", 80)
s2=student("amit", 90)
s3=student("rahul", 70)

print(s1>s2)
print(s2>s3)

#using str()
class student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    
    def __str__(self):
        return f"{self.name} is {self.age} years old"
    
Student=student("fatima", 20)
print(Student)
