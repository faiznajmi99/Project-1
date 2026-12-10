# Mutable = Can Change
# Immutable = unchangeable "can't modify"

# T = (20, 'Jessa', 35.75, [30,60,90])
#     T[0]   T[1]    T[2]      T[3]



# Creating Tuples
coordinates = (10, 20)
colors = ("red", "green", "blue", "cyan")

print("Coordinates:", coordinates)
print("Colors:", colors)

# Accessing elements
print("\nX coordinate:", coordinates[0])
print("Y coordinate:", coordinates[1])
print("Y coordinate:", coordinates[-1])

# Tuples are immutable
# coordinates[0] = 15  # This causes a TypeError

# Unpacking Tuple
x, y = coordinates
a, b, c, d = colors
print(f"\nUnpacked: x = {x}, y = {y}")
print(f"\nUnpacked Colors: = a = {a}, b = {b}, c = {c}")


# Checking data type
print(type(coordinates))



