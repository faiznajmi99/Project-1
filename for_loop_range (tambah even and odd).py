# basic for loop
print ("Counting from 1 to 5:")
for x in range(1, 6):       # 1, 2, 3, 4, 5
    print(x)
if x % 2 == 0:
    print(f"{x} is even")
else:
    print(f"{x} is odd")


# Range with step
print("\nEven numbers from 2 to 10:")       # \n is for new line
for x in range(2, 11, 2):       # 2, 4, 6, 8, 10
    print(x)


# Countdown
print("\nCountdown:")
for x in range(5, 0, -1):       # 5, 4, 3, 2, 1
    print(x)
print("Blast off Bro! JANGAN CAKAP ABABANG TAK PAYUNG")

