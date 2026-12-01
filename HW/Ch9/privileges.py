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

class Privileges:
    def __init__(self):
        self.privileges = ['can add post', 
                           'can delete post', 
                           'can ban user', 
                           'can check recent activities']

    def show_privileges(self):
        print('Admin: ')
        for privilege in self.privileges:
            print(f'\t{privilege}')

class Admin(User):
    def __init__(self, first_name, last_name, username, email):
        self.privileges = Privileges()
        super().__init__(first_name, last_name, username, email)

# admin = Admin('Lynn', 'Oo', 'Lynxcat', 'Lynnoo34@gmail.com')
# admin.privileges.show_privileges()