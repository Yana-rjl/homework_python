class User:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def get_name(self):
        print(self.name)

    def get_surname(self):
        print(self.surname)

    def get_user_info(self):
        print(f"{self.name} {self.surname}")

 