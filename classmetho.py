class User:
    no_of_users = 0

    def __init__(self, username):
       self.username = username
       User.no_of_users +=1

       @classmethod
       def user_count(cls):
           print(f"users:{cls.no_of_users}")

user1 = User("susan") 
User.user_count() 

user2 = User("ram")
user3 = User("sus")
user4 = User("sita")
User.user_count()