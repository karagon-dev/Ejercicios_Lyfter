import datetime
from functools import wraps

class InvalidTypeError(Exception):
    def __init__(self):
        super().__init__("No todos los parámetros son números. Por favor valide de nuevo.")

def log_call(func):
    def wrapper(num1, num2):
        now = datetime.datetime.now()
        result = func(num1, num2)
        print(f"func:{func.__name__} - args:{num1}, {num2} - {now} - result:{result}")
        return result
    return wrapper

def validate_numbers(func):
    @wraps(func)
    def wrapper(num1, num2):
        if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
            raise InvalidTypeError
        return func(num1, num2)
    return wrapper

@log_call
@validate_numbers
def multiply(num1, num2):
    return num1 * num2

try:
    print(multiply(2, 2))
except InvalidTypeError as error:
    print(error)
