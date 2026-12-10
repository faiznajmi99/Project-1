bill = float(input("Enter the total bill amount:   RM"))        # Float for decimal number
number_of_people = int(input("Number of People:    "))            # int for whole number
payment = bill / number_of_people           

print(str(payment)[0:4])            # [ ] can use for Indexing and slicing (this is just for add on)
print("Each person needs to pay:      RM{:.2f}".format(payment))    # :.2f is for 2 decimal places
print(f"Each person needs to pay:      RM{payment:.2f}")        # Boleh guna juga


# Question
# Bill amount: RM 150.75
# Number of people: 4
# Each person needs to pay: RM 37.69
# Please round the amount to 2 decimal places. Use the format method or f-string to display the result.