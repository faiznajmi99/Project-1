name = input("Enter your name: ")  # str for string (name or text)
weight = float(input("Enter your weight in kg: "))   # float for decimal number
height = float(input("Enter your height in meter: "))   # float for decimal number

bmi = weight / (height ** 2)   # ** is for power
print("DEBUG BMI:", bmi)
bmi_rounded = round(bmi, 2)   # round to 2 decimal places


if bmi < 18.5:
    weight_category = "Underweight, please gain some weight."
elif bmi < 25:
    weight_category = "Normal weight, keep it up!"
elif bmi < 30:
    weight_category = "Overweight, please do exercise regularly."
else:
    weight_category = "Obese, please consult a doctor for advice."      

print(f"{name}, your BMI is {bmi_rounded}")
print("Health Category:", weight_category)



