
print("Welcome to Assignment-1")


num1 = 10
num2 = 30
add = num1 + num2
print("Num1 =", num1)
print("Num2 =", num2)
print("Add =", add)


bmi = float(input("Enter the BMI Index:"))
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Very Overweight")
