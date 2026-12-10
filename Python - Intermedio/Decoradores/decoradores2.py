class InvalidTypeError(Exception):
    def __init__(self):
        super().__init__("No todos los parámetros son números. Por favor valide de nuevo.")

def validate_parameters(func):
    def wrapper(*args):
        for arg in args:
            if not isinstance(arg, (int, float)) or isinstance(arg, bool):
                raise InvalidTypeError
        return func(*args) 
    return wrapper

@validate_parameters
def sum_all_numbers(*args):
    total = 0
    for arg in args:
        total += arg
    print(total)
    return total

try:
    sum_all_numbers(5.5, 56, 82, -5, 965)
except InvalidTypeError as error:  
    print(error)