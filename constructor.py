class User:
    def __init__(self, uname, a):
        
        self.username=uname
        self.age=a

user1 = User("ram",2)
user2 = User(2,"susan")

print(user1.username, user1.age)
print(user2.username, user2.age)