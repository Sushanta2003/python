class User :
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def edit_username(self, username):
        self.username = username

    @staticmethod
    def check_username(username):
        if len(username) > 0:
            print("valid username")
        else:
            print("invalid username")


user1 = User("ram", 22)
User.check_username(user1.username)
user1.edit_username("")
User.check_username(user1.username)