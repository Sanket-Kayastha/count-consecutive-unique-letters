

# h = float(input("Enter your height in meters: "))
# w = float(input("Enter your weight in kg: "))

# print("Welcome to the BMI calculator.")
# print(f"height is {h}")
# print(f"weight is {w}")

# def body_mass_index(height, weight):
#     return round( weight / height)

# bmi = body_mass_index(height=163,weight=45)
# print(f"Ypur bmi is {bmi}")
# print("Your BMI is: ",bmi)

# if bmi <= 18.5:
#     print("You are underweight.")
# elif 18.5 < bmi <=24.9:
#     print("Your weight is normal.")
# elif 25< bmi <=29.29:
#     print("You are overweight.")
# else:
#     print("You are obese.")

string = input("Enter a String: ")

seen = set()
current_count = 0
max_count = 0

for s in string:
    if s not in seen:
        seen.add(s)
        current_count +=1
        max_count = max(max_count, current_count)
    else:
        seen.clear()
        seen.add(s)
        current_count = 1

print(f"Maximum number is: {max_count}")
