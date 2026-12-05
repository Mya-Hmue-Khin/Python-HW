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