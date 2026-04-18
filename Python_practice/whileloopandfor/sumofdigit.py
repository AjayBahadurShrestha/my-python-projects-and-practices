n = int(input("Enter any positive number: "))
a = n
digit_sum = 0

while n > 0:
    R = n % 10
    digit_sum += R  
    n = n // 10

print(f"The sum of digits of {a} is {digit_sum}")