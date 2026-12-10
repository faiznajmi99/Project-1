is_sunny = True
is_raining = False


print("Is it sunny today?", is_sunny)
print("Is it raining today?", is_raining)


# Boolean Operations
print("AND:", is_sunny and is_raining)  # False
print("Or:,", is_sunny or is_raining)   # True
print("NOT:", not is_raining)           # True


# Comparison Results
age = 28
print("Age >= 28:", age >= 28)      # True
print("Age < 30:", age < 30)        # False
print("Age == 28:", age == 28 or age == 20)      # True


text = "My name is Faiz and I am 25"

age = text[25:27]

print(age)
print(type(age))


age_new = int(age) + 1
print(age_new)
print(type(age_new))
