n = int(input("Enter any positive number: "))
a = n
rev = 0

for _ in range(len(str(n))):
    R = n % 10
    rev = rev * 10 + R
    n = n // 10

print(f"reverse number of {a} is {rev}")