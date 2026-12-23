class User():
    def __init__(self, name, is_logged):
        self.name = name
        self.is_logged = is_logged

class UserNotLoggedInError(Exception):
    def __init__(self):
        super().__init__("Usuario no autenticado")

user = User("Kenny", False)

def requires_login(func):
    def wrapper(User):
        if User.is_logged == True:
            func(User)
        else:
            raise UserNotLoggedInError
        return
    return wrapper

@requires_login
def load_user_profile(User):
    print(f"Bienvenido, {User.name}")

try:
    load_user_profile(user)
except UserNotLoggedInError as error:
    print(error)
