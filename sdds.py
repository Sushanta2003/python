class Person:

 def __init__ (self, name, age):
    self.username=name
    self.age=age

 def greet(self):
    print("hello my name is" + self.username)

p1 = Person("john",36) 
p1.greet()  
