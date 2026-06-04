class Person:

   def __init__(self, username):
      self.username = username

class Student(Person):
   def info(self):
      return f"username: {self.username}, Role: Student"
   
class Teacher(Person):
   
   def info(self):
     return f"username: {self.username}, Role: Teacher"
   
p = Person("ram") 
print(p.info()) 
s = Student("susanta")
print(s.info()) 
t = Teacher("sita")
print(t.info()) 
      
