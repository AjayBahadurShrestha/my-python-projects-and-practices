 #5. Write a Python program to determine whether the speed limit exceeds 110 km per hour. If 
# the speed exceeds 110, then fine = 300, otherwise fine = 0. Display fine. 

# Program to check speed limit and calculate fine

speed = float(input("Enter the speed in km per hour: "))

if speed > 110:
    fine = 300
else:
    fine = 0

print(f"Speed: {speed} km/h")
print(f"Fine: {fine}")
