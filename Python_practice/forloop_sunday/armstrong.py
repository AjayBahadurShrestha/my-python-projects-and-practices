n = int(input("Enter any positive number: "))
org = n
arm = 0

for digit in str(n):
    arm += int(digit) ** 3

if arm == org:
    print("armstrong number")
else:
    print("is not armstrong number")