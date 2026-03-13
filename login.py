def login(func):
    def wrapper():
        print("You are logged in")
        func()
        print("Edit Successfully done")
    return wrapper

@login
def edit():
    print("You have permission to edit")
edit()
