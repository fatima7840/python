# instance attributes and class attributes
class employee:
    company="tech solutions"
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
        
    def display(self):
        print("company:", employee.company)
        print("name:", self.name)
        print("salary:", self.salary)
        
employee1=employee("amit", 40000)
employee2=employee("aman", 45000)
employee1.display()
employee2.display()   

# the dict attribute
class student:
    school="ABC School"
    def __init__(self, name, age):
        self.name=name
        self.age=age  
        
student1=student("fatima", 20)
print(student1.__dict__)
print(student.__dict__["school"])  

# multiple objects with a single class
class product:
    category="electronics"
    def __init__(self, name, price):
        self.name=name
        self.price=price
        
    def display(self):
        print("category:", product.category)
        print("product:", self.name)
        print("price:", self.price)
        
product1=product("laptop",50000)
product2=product("keyboard", 2000)
product3=product("mouse:",500)
products=[product1, product2, product3]

for product in products:
    product.display()
    print("----------------------")   
    
# constructor initialization with calculators
class rectangle:
    def __init__(self, length, width):
        self.length=length
        self.width=width
        
        self.area=length*width
        self.perimeter=2*(length+width)
        
    def display(self):
        print("length:", self.length)
        print("width:", self.width)
        print("area:", self.area)
        print("perimeter:", self.perimeter)
        
rectangle1=rectangle(10, 5)
rectangle1.display()

# constructor validation
class student:
    def __init__(self, name, marks):
        if not name.strip():
            raise ValueError("student name cannot be empty")
        if not 0<=marks<=100:
            raise ValueError("marks must be between 0 and 100")
        self.name=name
        self.marks=marks 
    
    def display(Self):
        print("name:", Self.name)
        print("marks:",Self.marks) 

student1=student("fatima", 88)
student1.display() 

class student:
    def __init__(self, name):
        self.name=name
        print("object initialized")
    def display(Self):
        print("student name:", Self.name)   
        
student1=student("fatima")
student1.display()   

class student:
    def __init__(self, name, age="none"):
        self.name=name
        self.age=age
    def display(self):
        print("name:", self.name)
        print("age:", self.age)
student1=student("fatima")
student2=student("preeti", 20)
student1.display()
student2.display() 

# del() method
class student:
    def __init__(self, name):
        self.name=name
        print("student object created")
    def __del__(self):
        print("student object finalized")
        
student1=student("fatima")
print(student1.name)
del student1
print("program continues")  

# practical programs
# program1:student management
class student:
    school="ABC School"
    def __init__(self, name, roll_number, marks):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
        
    def display(self):
        print("school:", student.school)
        print("name:", self.name)
        print("roll_number:", self.roll_number)
        print("marks:", self.marks)
        
    def calculategrades(self):
        if self.marks>=90:
            return"A"
        
        elif self.marks>=75:
            return"B"
        
        elif self.marks>=60:
            return"c"
        
        else:
            return "D"
        
student1=student("fatima", 101, 95)
student2=student("anjali", 102, 70)
student1.display()
print("grade:", student1.calculategrades()) 
student2.display()
print("grade:", student2.calculategrades())

# program2:employee salary calculator
class employee:
    company="tech solutions"
    def __init__(self, name, basic_salary):
        self.name=name
        self.basic_salary=basic_salary
        self.hra=basic_salary*0.20
        self.da=basic_salary*0.10
        self.total_salary=(self.basic_salary+self.hra+self.da)
        
    def display(self):
        print("employee:", self.name)
        print("basic_salary:", self.basic_salary)
        print("HRA:", self.hra)
        print("DA:", self.da)
        print("total_salary:", self.total_salary)
        
employee1=employee("aman", 30000)
employee1.display() 

# bank account initialization
class bankaccount:
    bank_name="national bank"
    def __init__(self, account_no, holder_name, balance=0):
        self.account_no=account_no
        self.holder_name=holder_name   
        self.balance=balance
        
    def deposit(Self, amount):
        if amount<=0:
            print("invalid deposit")
            return
        Self.balace+=amount
        print("deposit successful")
        
    def show_balance(self):
        print("bank:", bankaccount.bank_name) 
        print("account:",self.account_no)
        print("holder:", self.holder_name)
        print("balance:", self.balance)
        
account1=bankaccount("101", "amit", 10000)
account2=bankaccount("102", "aman")
account1.show_balance()
account2.show_balance() 

# circle
class circle:
    pi=3.14159
    def __init__(self, radius):
        if radius<=0:
            raise ValueError("radius must be positive")
        self.radius=radius
        
    def calculate_area(self):
        return circle.pi*self.radius**2
    
    def calculate_circumference(self):
        return 2*circle.pi*self.radius 
    
    def display(self): 
        print("radius:", self.radius)
        print("area:", self.calculate_area())
        print("circumference:", self.calculate_circumference())
        
circle1=circle(9)
circle1.display()          
             
                    
                                                       
                                        