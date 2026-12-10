
# Reading entire file
# with open("/Users/Paeh/Desktop/Data Science (python)/Python (Fundamental)/Workshop Day 2/example.txt", "r") as file:  # 'r' is for reading
#     content = file.read()
#     print("File content:")
#     print(content)


# print(f"\nSum of all numbers: {count}")

# Reading all lines into a list
with open("/Users/Paeh/Desktop/Data Science (python)/Python (Fundamental)/Workshop Day 2/example.txt", "r") as file:
    lines = file.readlines()
    print("Lines:", lines)      # 
    print("\nAll Lines:")
    for i, line in enumerate(lines, 1):     # i is a counter
        print(f"Line {i}: {line.strip()}")

    print("\nUsing a counter:")

# count = 1
# for line in lines:                              # this is same using "Reading all lines into a list"
#     print(f"Line {count}: {line.strip()}")
#     count = count + 1