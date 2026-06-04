class User:
    
    def set_username(self,username):
        self.username = username

    def set_age(self,age):
        self.age = age

user1 = User()
user2 = User()
user2.set_username("roanldo")
user2.set_age(41)
user1.set_username("susanta")
user1.set_age("ram")

print(user1.username, user1.age)
print(user2.username, user2.age )
