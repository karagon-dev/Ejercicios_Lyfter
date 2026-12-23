def repeat_twice(func):
    def wrapper(name):
        func(name)
        func(name)
    return wrapper

@repeat_twice
def greeting(name):
    print(f"Hola, {name}")

greeting("Kenny")