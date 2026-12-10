# iterating through a string
word = "Python"

print("Letters in the word:")
for letter in word:
    print(letter)

print("Letters in the word:")
for x in word:
    if x == "h":
        print("this word is contains the letter h")

word = str("123456")
for x in word:
    x = int(x)
    if x % 2 == 0:      # == is for comparison, = is for assignment
        print(f"\n{x} is an even number")       # f-string formatting {} to display the value of x
    else:
        print(f"\n{x} is an odd number")

# Iterating through a list
fruits = ["apple", "banana", "cherry"]
print("\nFruits:")
for fruit in fruits:
    print(f"\nI like {fruit}")
for fruit in fruits:        # Condition
    if fruit == "banana":
        print(f"\nI like {fruit} the most Bro!")
    