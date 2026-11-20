class User:
    def __init__(self, first_name, last_name, username, email):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email

    def describe_user(self):
        print("User's Information: ")
        print(f"\t{self.first_name}, {self.last_name}, {self.username}, {self.email}")

    def greet_user(self):
        print(f"Hello, {self.username}! Welcome back!")

user1 = User('Mya', 'Khin', 'Lynx_Cat', 'Lynxcat022@gmail.com')
print(user1.first_name)
print(user1.last_name)
print(user1.username)
print(user1.email)

user1.describe_user()
user1.greet_user()

user2 = User('Bryan', 'Cole', 'Bryan_Cole', 'Bryan457@gmail.com')
print(f"\n{user2.first_name}")
print(user2.last_name)
print(user2.username)
print(user2.email)

user2.describe_user()
user2.greet_user()