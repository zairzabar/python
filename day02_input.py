#input practice: simple age calculator
age = int(input("Enter your age: "))

if age < 18:
    print("You are not eligible for voting.")
else:
    print("You are eligible for voting.")

# arithmetic operations: BMI calculator
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)
print("Your BMI is:", bmi)

#conditions and if else statements.
username = input("Enter your username: ")
password = input("Enter your password: ")
if username == "admin" and password == "1234":
    print("Login successful!")
else:
    print("Invalid username or password.")