# using break
print("Finding first even numbers:")
for num in range(1, 10):
    if num % 2 == 0:
        print(f"Found bro: {num}")
    if num == 7:
        break       # If the even number keep count, interrupt it using break 'cmd+print' or 'ctrl + C' to stop the loop



print("\n Finding even numbers below 7:")
for num in range(1, 10):
    if num % 3 == 0:        # % is for modulus, to find remainder, using divide by 3, if remainder is 0, then it is even number
        print(f"Found bro: {num}")
    if num == 7:        # answer is odd numbers 3 and 6, because 3 and 6 are divisible by 3, but 7 is not divisible by 3, so it will break the loop
        break       # If the even number keep count, interrupt it using break 'ctrl + C



# using continue
print("\n Printing odd numbers:")
for num in range(1, 10):
    if num % 2 == 0:
        continue    # skip to next iteration
    print(f"Found odd number: {num}")
     