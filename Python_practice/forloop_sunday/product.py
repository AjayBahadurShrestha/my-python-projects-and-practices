n = int(input("Enter any positive number: "))
org = n
digit_prod = 1


for _ in range(len(str(n))):
    R = n % 10
    digit_prod *= R
    n = n // 10

print(f"The product of digits of {org} is {digit_prod}")