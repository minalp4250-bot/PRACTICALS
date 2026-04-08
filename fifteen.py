from pymongo import MongoClient

# connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["school"]
collection = db["students"]

# (i) Add data
def add_data():
    data = {"name": "Rahul", "marks": 70}
    collection.insert_one(data)
    print("Data added")

# (ii) Remove data
def remove_data(name):
    result = collection.delete_one({"name": name})
    if result.deleted_count > 0:
        print("Data removed")
    else:
        print("Not found")

# (iii) Display data (check file/collection)
def display_data():
    data = list(collection.find())
    if len(data) == 0:
        print("Not found")
    else:
        for d in data:
            print(d)

# function calls
add_data()
display_data()
remove_data("Rahul")
display_data()