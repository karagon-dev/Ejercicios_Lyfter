def my_decorator(func):
    def wrapper(param1, param2):
        print(f"Parameters: {param1} and {param2}")
        result = func(param1, param2)
        print(f"Result: {result}")
        return result
    return wrapper

@my_decorator
def sum_numbers(param1, param2):
    return param1 + param2

sum_numbers(1, 3)