n = int(input("Enter any positive number: "))
l = len(str(n))
org = n
arm = 0


for digit in str(n):
    arm += int(digit) ** l

if arm == org:
    print("armstrong number")
else:
    print("is not armstrong number")