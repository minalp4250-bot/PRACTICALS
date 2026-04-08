class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Woof")

class Cow:
    def speak(self):
        print("Moo")

animals = [Cat(), Dog(), Cow()]

for a in animals:
    a.speak()