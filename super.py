class parent:# example without super
    def display(self):
        print("parent display method")
        
class child(parent):
    def display(self):
        print("child display method") 
        parent.display(self)
child1=child()
child1.display()  

class parent:# example using super
    def display(self):
        print("parent display method")
        
class child(parent):
    def display(self):
        print("child display method") 
        super().display()
child1=child()
child1.display()

# using super with constructors
class person:
    def __init__(self, name, age):
        self.name=name
        self.age=age

class student(person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course=course
        
    def display(self):
        print("name:", self.name) 
        print("Age:", self.age)
        print("course:", self.course)
        
student1=student("fatima", 20, "python")
student1.display() 

# method overriding
class animal:
    def sound(self):
        print("animals make a sound")
        
class dog(animal):
    def sound(self):
        print("dog barks")
        
dog1=dog()
dog1.sound() 

# callin the parent method after overriding
class animal:
    def sound(self):
        print("animals make a sound")
        
class dog(animal):
    def sound(self):
        super().sound()
        print("dog barks")
        
dog1=dog()
dog1.sound()

# method resolution order
class A:
    def show(self):
        print("class A")
        
class B:
    def show(self):
        print("class B")

class C:
    def show(self):
        print("class C")
        
class D(B, C):
    pass

obj=D()
obj.show()
print(D.mro())

# inheritance and attribute access
class employee:
    company="tech solutions"
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
        
class manager(employee):
    def show_details(self):
        print("company:", self.company) 
        print("name:", self.name)
        print("salary:", self.salary)
        
manager1=manager("aman", 50000)
manager1.show_details()

# checking inheritance relationships
# issubclass
class animal:
    pass

class dog(animal):
    pass

class cat:
    pass 

print(issubclass(dog, animal)) 
print(issubclass(cat, animal)) 

# isinstance

class animal:
    pass

class dog(animal):
    pass

dog1=dog()
print(isinstance(dog1,dog))
print(isinstance(dog1, animal))

# accessing parent class
class A:
    pass

class B:
    pass

class c(A, B):
    pass

print(c.__bases__)

# inheritance with different constructors
class person:
    def __init__(self, name):
        self.name=name
        
class student(person):
    def __init__(self, course):
        self.course=course 
        
student1=student("Python")
print(student1.course)  

class person:
    def __init__(self, name):
        self.name=name
        
class student(person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course=course 
        
student1=student("aman","Python")
print(student1.name)
print(student1.course) 

# multiple inheritance and super()

class A:
    def show(Self):
        print("class A")
        super().show()
        
class B:
    def show(self):
        print("class B")
        super().show()
        
class C:
    def show(Self):
        print("class C")
        
class D(A, B, C):
    pass

obj=D()
obj.show()
    
    
# private and protected like attributes in inheritance
# public attributes

class parent:
    def __init__(self):
        self.name="amit"
        
class child(parent):
    pass

obj=child()
print(obj.name)

# protected like attributes
class parent:
    def __init__(self):
        self._salary=50000
        
class child(parent):
    def display(self):
        print("salary:", self._salary)
        
obj=child()
obj.display()

# private like attributes
class parent:
    def __init__(self):
        self.__password="secret"
        
    def show_password(self):
        print(self.__password)    
        
class child(parent):
    def display(self):
        self.show_password()
        
obj=child()
obj.display()

# program 1: person and student
class person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
        
    def display_person(self):
        print("name:", self.name)
        print("age:", self.age)
        
class student(person):
    def __init__(self,name, age, course):
        super().__init__(name, age)
        self.course=course
        
    def display_student(self):
        self.display_person()
        print("course:", self.course)
        
student1=student("aman", 22, "python")
student1.display_student()

#program 2: employee and manager
class employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
        
    def display(self):
        print("name:", self.name)
        print("salary:", self.salary)
        
class manager(employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department=department
        
    def display(self):
        super().display()
        print("departemnt:", self.department)
        
manager1=manager("amit", 30000, "it")
manager1.display()  

#program 3: vehicle and car
class vehicle:
    def __init__(self, brand, speed):
        self.brand=brand
        self.speed=speed
        
    def display_vehicle(self):
        print("brand:", self.brand)
        print("Speed:", self.speed)
        
class car(vehicle):
    def __init__(self, brand,speed, fuel_type):
        super().__init__(brand,speed)
        self.fuel_type=fuel_type 
        
    def display_car(self):
        self.display_vehicle()
        print("fuel type:", self.fuel_type) 
        
car1=car("toyota", 200, "diesel")
car1.display_car()  \
    
# program 4: animal and sound
class animal:
    def sound(self):
        print("animals make a sound")
        
class dog(animal):
    def sound(self):
        print("dog barks")
        
class cat(animal):
    def sound(self):
        print("cat meows")
        
dog1=dog()
cat1=cat()
 
dog1.sound()
cat1.sound() 

# program 5: multiple inheritance
class camera:
    def takephoto(self):
        print("photo captured")
        
class musicplayer:
    def play_music(self):
        print("music is playing")
        
class smartphone(camera, musicplayer):
    def makecall(self):
        print("calling......")

phone=smartphone()
phone.takephoto()
phone.play_music()
phone.makecall()  

# program 6: hierarchical inheritance
class shape:
    def show_catergory(self):
        print("this ais a geomatric shape")
        
class circle(shape):
    def calculate_area(self, radius):
        return 3.14159* radius**2
    
class rectangle(shape):
    def calculate_area(self, length, width):
        return length * width
    
circle1=circle()
rectangle1=rectangle()   

circle1.show_catergory()
print("circle area:", circle1.calculate_area(7))

rectangle1.show_catergory()
print("rectangle area:", rectangle1.calculate_area(10, 5)) 

# multilevel inheritance

class person:
    def __init__(self, name):
        self.name=name
        
class employee(person):
    def __init__(self, name, employee_id):
        super().__init__(name)
        self.employee_id=employee_id
        
class manager(employee):
    def __init__(self, name, employee_id, department):
        super().__init__(name, employee_id)
        self.department=department 
    
    def display(self):
        print("name:", self.name)
        print("employee id:", self.employee_id)
        print("department:", self.department)
        
manager1=manager("aman", 101, "It")
manager1.display()    


            












































































































































     
    
            








































 
                                               

