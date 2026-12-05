from user import User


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