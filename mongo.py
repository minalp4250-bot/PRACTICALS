from pymongo import MongoClient

# connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# create database and collection
db = client["school"]
collection = db["students"]

# (i) Insert two students
collection.insert_many([
    {"name": "Rahul", "marks": 80},
    {"name": "Priya", "marks": 35}
])

# (ii) Read all documents
print("All Students:")
for student in collection.find():
    print(student)

# (iii) Update marks of a student
collection.update_one({"name": "Priya"}, {"$set": {"marks": 50}})
print("\nAfter Update:")
for student in collection.find():
    print(student)

# (iv) Delete a student
collection.delete_one({"name": "Rahul"})
print("\nAfter Delete:")
for student in collection.find():
    print(student)