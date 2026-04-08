class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(self.name, self.roll_no, self.marks)

    def result(self):
        if self.marks >= 40:
            print("Pass")
        else:
            print("Fail")


# create objects
s1 = Student("Rahul", 1, 60)
s2 = Student("Priya", 2, 30)

# call methods
s1.display()
s1.result()

s2.display()
s2.result()