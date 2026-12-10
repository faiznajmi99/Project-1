score = 45

if score >= 90:
    grade = 'A'
    print("Excellent! You scored an A.")
elif score >= 70:
    grade = 'B'
    print("Good job! You scored a B.")
elif score >= 50:
    grade = 'C'
    print("You scored a C. Keep trying!")
else:
    grade = 'D'
    print("You scored a D. You need to improve.")       

print(f"your grade is: {grade}")

