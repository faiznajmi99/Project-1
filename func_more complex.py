# Function to check if number is even
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print ("Is 4 even?", is_even(4))
print("Is 7 even?", is_even(7))

# Function to find maximum of two numbers
def find_max(a, b):
    if a > b:
        return a
    else:
        return b

max_num = find_max(10, 20)
print(f"Maximum: {max_num}")

# Function to calculate average
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total/count

scores = [85, 90, 73, 99, 88]
avg = calculate_average(scores)
print(f"Average_score {avg}")