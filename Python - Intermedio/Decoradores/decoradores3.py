from datetime import date

class IlegalAgeError(Exception):
    def __init__(self):
        super().__init__("No tiene la edad legal para entrar.")

class User():
    def __init__(self, date_of_birth, name):
        self.date_of_birth = date_of_birth
        self.name = name

    @property
    def age(self):
        today = date.today()
        age = today.year - self.date_of_birth.year
        if today.month < self.date_of_birth.month or today.month == self.date_of_birth.month and today.day < self.date_of_birth.day:
            age -= 1
        return age

def age_validator(func):
    def wrapper(User):
        if User.age < 18:
            raise IlegalAgeError
        else: func(User)
        return
    return wrapper

@age_validator
def enter_club(User):
    print(f"{User.name}, bienvenido.")

person = User(date(2001, 9, 16), "Kenny")

try:
    enter_club(person)
except IlegalAgeError as error:
    print(error)