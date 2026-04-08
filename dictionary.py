# (i) Create dictionary
students = {
    1: 75,
    2: 60,
    3: 90,
    4: 50,
    5: 80
}

# (ii) Find student with highest marks
max_roll = max(students, key=students.get)
print("Highest Marks Student:", max_roll, "Marks:", students[max_roll])

# (iii) Update marks of a roll number
roll = 2
students[roll] = 85   # updated marks

# (iv) Delete a student
del students[4]

# (v) Display final dictionary
print("\nFinal Dictionary:")
for r, m in students.items():
    print("Roll No:", r, "Marks:", m)