# Basic while loop
count = 1

while count <= 5:
    print(f"\ncount: {count}")
    count += 1  # Increment the count by 1  
print (f"\nLoop finished!")

# Loop control (break and continue)
# Using break
print("Finding First Even Number:")
for num in range(1, 11):
    if num % 2 == 0:
        print(f"\nFirst even number found: {num}")
        break  # Exit the loop when the first even number is found and immediately stop the loop


# Using continue
print("\nFinding Even Numbers:")
for num in range(1, 11):
    if num % 2 != 0:
        continue  # Skip the rest of the loop for odd numbers and move to the next iteration
    print(f"\n{num} is an even number")

        
