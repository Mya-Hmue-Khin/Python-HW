class User:
    def __init__(self, first_name, last_name, username, email):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.login_attempts = 0

    def describe_user(self):
        print("User's Information: ")
        print(f"\t{self.first_name}, {self.last_name}, {self.username}, {self.email}")

    def greet_user(self):
        print(f"Hello, {self.username}! Welcome back!")

    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f'Login attempts: {self.login_attempts}')

    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f'Login attempts reset to {self.login_attempts}!')


user = User('Amy', 'Jones', 'Amy_Dreamer', 'Amy123@gmail.com')
user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()

user.reset_login_attempts()
print(user.login_attempts)