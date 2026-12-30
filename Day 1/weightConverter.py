weight=float(input("Enter your weight:"))
unit=input("Enter the unit (K or L)")
if unit=="K":
    weight=weight*2.205
    unit=="Lbs"
    print(weight)
elif unit=="L":
    weight=weight/2.205
    unit=="Kgs"
    print(weight)
else:
    print(f"{unit} is not valid")

print(f"Your weight is {round(weight,1)}{unit}")