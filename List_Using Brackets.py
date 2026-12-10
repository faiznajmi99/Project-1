# Using " [ ] "

# T = (20, 'Jessa', 35.75, [30,60,90])
#     T[0]   T[1]    T[2]      T[3]

# Creating Lists
fruits = ["apple", "banana", "cherry"]      # "" is for string, [] is for list      #apple - 0, banana - 1, cherry - 2
numbers = [1, 2, 3, 4, 5]                   # [] without "" is for numbers, list of integers
mixed = [1, "hello", 3.14, True, 2, 32.2]


print ("\nFruits:")
print("Numbers:", numbers)
print("Mixed:", mixed)

# assessing elements
print("\nFirst fruit:", fruits[-1])        # Accessing the first element, [0] is the index of the first element
print("Second fruit:", fruits[1]) 
print("Third fruit:", fruits[0])      
print("Last fruit:", fruits[-2]) # Accessing the last element



# Modifying List
fruits.append("orange")       #Add to end
print("\nAfter adding orange:", fruits)

fruits.insert(1, "grape")       # insert at position
print("After inserting grape:", fruits)

fruits.remove("banana")     # Remove an item
print("After removing banana:", fruits)

fruits.insert(-6, "Kiwi")
print("After add on some more fruits:", fruits)

# list Slicing
print("\n first two fruits:", fruits[0:2])        # 0, 1
print("All fruits:", fruits[:])          # last two fruits

print(fruits)
fruits[1] = "Durian"  # Change the second fruit to Durian
print(fruits)

print(mixed[1:4])   # 1, 2, 3
