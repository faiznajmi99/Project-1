# Logical Operators
a = True
b = False  

print("a =", a, ", b =", b)
print("a and b:", a and b)  # False (both must be True)
print("a or b:", a or b)    # True (at least one must be True)  
print("not a:", not a)      # False 
print("not b:", not b)      # True

# Practical Example
age = 20
has_license = True
can_drive = age >= 18 and has_license
print("can_drive:", can_drive)  # True (both conditions must be True)