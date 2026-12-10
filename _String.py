# String Basic
first_name = "Muhammad Faiz Najmi"
last_name = "bin Mohd Fauzi"
full_name = first_name + " " + last_name
print("Full Name:", full_name)



# String Methods
text = "  Hello, Python! "
print("Orignal:", text)
print("Upper:", text.upper())
print("Lower:", text.lower())
print("strip:", text.strip())   # Remove whitespace
print("replace:", text.replace("Python", "World"))




# String formatting
age = 27
message = f"My name is {first_name} {last_name} and I am {age} years old."
print(message)




# String Indexing and 
word = "Python"
print("First character:", word[0])  # Indexing starts at 0
print("First character:", word[-6]) 
print("Second character:", word[1])  
print("Last character:", word[-1])
print("Last Character:", word[5])
print("Second Last Character:", word[-2])
print("Substring:", word[0:3])  # "pyt" 0,1,2
# 0 >= x < 3
