# class Dog:
#     def speak(self):
#         print("bark")

# class Cat:
#     def speak(self):
#         print("meow")      
        
# class Man:
#     def speak(self):
#         print("talk")

# for animal in (Dog(), Cat(), Man()):
#    animal.speak()


# Create a class Cat with a method sound that prints "Meow"
# Create a class Fox with a method sound that prints "Wa-pa-pa-pa-pa-pow!"
# Create objects c1 = Cat() and f1 = Fox()
# Call sound() on both objects

class Cat:
    def sound(self):
        print("meow")

class Fox:
    def sound(self):
        print("Wa-pa-pa-pa-pa-pow!") 

c1 = Cat()
c2 = Fox()

for x in (c1, c2):
 x.sound()


#  1. Payment System Problem

# A company supports different payment methods like Credit Card, PayPal, and Bitcoin. Each payment method has a function pay() but works differently.

# 👉 Task:

# Design a Python program using polymorphism where:

# Each payment method has a pay() method
# Each method prints a different payment message


class Creditcard:
   def pay(self):
      print("the payment is done using credit card")

class Paypal:
   def pay(self):
      print("The payment is done through Paypal")  

class Bitcoin:
   def pay(self):
      print("the payment is done using Bitcoin")      

m1= Creditcard()
m2 = Paypal()
m3 = Bitcoin()

for x in (m1,m2,m3):
   x.pay()
