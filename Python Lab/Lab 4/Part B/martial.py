



marital_status = input("Enter marital status (married/unmarried): ")
gender = input("Enter gender (male/female): ")
age = int(input("Enter age: "))

if marital_status == "married":
    print("Driver is insured")
elif gender == "male" and age > 30:
    print("Driver is insured")
elif gender == "female" and age > 25:
    print("Driver is insured")
else:
    print("Driver is not insured")