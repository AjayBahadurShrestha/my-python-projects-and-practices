n = int(input("Enter any positive number: "))
a = n
digit_sum = 0


for _ in range(len(str(n))):
    R = n % 10
    digit_sum += R
    n = n // 10

print(f"The sum of digits of {a} is {digit_sum}")