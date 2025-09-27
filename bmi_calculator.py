"""
bmi_calculator.py

Description:
This Python script calculates the Body Mass Index (BMI) of a person.
The user provides their weight (in kilograms) and height (in meters), and the script calculates the BMI.
It also categorizes the result into Underweight, Normal weight, Overweight, or Obese.

Usage:
1. Run the script in a Python environment.
2. Enter your weight in kilograms.
3. Enter your height in meters.
4. The script will calculate your BMI and display the category.

Example:
$ python bmi_calculator.py
Enter your weight (kg): 70
Enter your height (m): 1.75
Your BMI is 22.86, which is considered Normal weight.
"""

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

def categorize_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def main():
    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (m): "))
        bmi = calculate_bmi(weight, height)
        category = categorize_bmi(bmi)
        print(f"Your BMI is {bmi:.2f}, which is considered {category}.")
    except ValueError:
        print("Invalid input! Please enter numeric values for weight and height.")

if __name__ == "__main__":
    main()
