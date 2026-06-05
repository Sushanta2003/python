# Create a class ScoreBoard
# Add an __init__ with a score parameter and store it as a private attribute
# Add a method called get_score that returns the private score
# Create an object s1 with a score of 0
# Print the score of s1


# class ScoreBoard:
#  def __init__(self,score):
#      self.__score = score


#  def get_score(self):
#       return self.__score 

# s1 =  ScoreBoard(0) 
# print(s1.get_score())  



class Human:
   def __init__(self,age,name):
      self.name = name
      self.__age = age

   def get__age(self):
      return self.__age
   
   def set__age(self, age):
      if age > 0:
         self.__age = age
      
      else:
         print("age must be positive")
      
s1 = Human(-1, "susanta")
print(s1.get__age ())
s1.set__age(50)
print(s1.get__age())




