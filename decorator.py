def my_decorator(func):
    def wrapper():
        print("Starting timer.....")
        func()
        print("Done!")
    return wrapper

@my_decorator
def greet():
    print("Hello, Students!")

greet()