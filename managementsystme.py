# Student Management System

# Create a Student class where:

# marks is a private variable.
# A getter method returns the marks.
# A setter method allows marks to be updated only if they are between 0 and 100.


class Student:
  def __init__(self,marks,name):
    self.__marks= marks
    self.name = name

  def get__marks(self):
    return self.__marks
  
  def set__marks(self,marks):
    if 0<= marks <=100:
      self.__marks = marks

    else:
      print("the marks must be in between 0 and 100")

s1 = Student(50,"susanta")  
print("marks is :",s1.get__marks(), "and",s1.name,"is the name of the student ")  
s1.set__marks(39) 
print("updated marks is :", s1.get__marks())
s1.set__marks(200)
