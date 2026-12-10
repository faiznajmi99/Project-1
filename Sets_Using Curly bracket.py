# Set in python
# s = {20, 'jessa', 35.75}
# This is unchangeabble, canot modify but can Add and Remove

#Create a set
fruits = {"apple", 
          "banana", 
          "cherry", 
          "apple"}    # duplicate 'apple' ignored
print(fruits)
# output {banana, cherry, apple}

#add an item
fruits.add("orange")
print(fruits)

# Remove an item
fruits.remove("banana")

# check memberhsip
(print("apple" in fruits)) 