# with inheritance code
class employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
        
    def display(self):
        print("name:", self.name)
        print("salary:", self.salary)
        
class manager(employee):
    pass
class developer(employee):
    pass

Manager=manager("amit", 50000)
Developer=developer("aman", 45000) 
Manager.display()
Developer.display() 

class Animal:
    def eat(Self):
        print("animal is eating")
        
class dog(Animal):
    def bark(self):
        print("dog is barking")
dog1=dog()
dog1.eat()
dog1.bark()

# parent class and child class
class vehicle:
    def start(self):
        print("vehicle started")
    def stop(Self):
        print("vehicle stopped")
        
class car(vehicle):
    def play_music(self):
        print("music started")

car1=car()
car1.start()
car1.play_music()
car1.stop()

# single inheritance
class Animal:
    def eat(self):
        print("Animal is eating food")
        
class dog(Animal):
     def bark(self):
         print("dog barks")

dog1=dog()
dog1.eat()
dog1.bark() 

# multilevel inheritance
class vehicle:
    def start(self):
        print("vehicle started")
    def stop(Self):
        print("vehicle stop") 

class car(vehicle):
    def functions(self):
        print("it has various functions")
        
class bike(car):
    def features(self):
        print("various features")
        
bike1=bike()
bike1.start()
bike1.functions()
bike1.features()
bike1.stop()  

# multiple inheritance
class Father:
    def father_property(self):
        print("father owns a house")

class Mother:
    def mother_property(self):
        print("mother owns a car")
        
class child(Father, Mother):
    def child_details(self):
        print("child inherits from both parents")
        
child1=child()

child1.father_property()
child1.mother_property()
child1.child_details()  

# hierarchical inheritance
class animal:
    def domestic(Self):
        print("this are domestic animal") 
        
class Dog(animal):
    def loyal(Self):
        print("dog is a loyal animal")
        
class Cat(animal):
    def cute(Self):
        print("cat is a cute animal")
        
dog1=Dog()
cat1=Cat()

dog1.domestic()
dog1.loyal()

cat1.domestic()
cat1.cute()

# hybrid inheritance
class person:
    def show_person(self):
        print("Person information")

class student(person):
    def study(Self):
        print("student is studying")
        
class employee(person):
    def work(self):
        print("employee is working")
        
class workingstudent(student, employee):
    def show_status(self):
        print("student and employee")
        
person1=workingstudent()

person1.show_person()
person1.study()
person1.work()
person1.show_status()        
                                    
        
                                                                                         
                                            