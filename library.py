# Base class
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


# Derived class
class EBook(Book):
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)  # call parent constructor
        self.file_size = file_size

    # Method overriding
    def display_info(self):
        super().display_info()  # call parent method
        print("File Size:", self.file_size, "MB")


# Create objects
b1 = Book("Python Basics", "John", 300)
e1 = EBook("Learn Python", "Smith", 200, 5)

# Call methods
print("Book Details:")
b1.display_info()

print("\nEBook Details:")
e1.display_info()