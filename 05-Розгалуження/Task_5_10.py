age_str, sex = input().split()
age = int(age_str)

if age < 18 or (sex == "f" and age >= 60) or (sex == "m" and age >= 65):
    print("yes")
else:
    print("no")