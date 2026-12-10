# Dictionary in Python
# d {'a': 10, 'b':20, 'c': 30}

# Creating Dictionaries
student = {
    "name": "Alice",        # name = key,   Alice = Value
    "age": 20,              # Same goes name and Alice
    "grade": "A"
}

print("Students", student)

# Assessing Value
print("\nName:", student["name"])
print("Age:", student.get("age"))


# Adding/updating values
student["email"] = "alice@gmail.com"
student["age"] = 21
print("\nUpdated student:", student)

# Removing items
del student["grade"]    # also can use " .pop "
print("After removing grade:", student)

#Dictionary Method
print("\nKeys:", student.keys())
print("values:", student.values())
print("Items:", student.items())

# Assessing values
# print(\nName:", student[name]")
# print("\Age:", student.get("age"))
# print("email:", student.get("email"))
# print("height:", student.get*"height"))

