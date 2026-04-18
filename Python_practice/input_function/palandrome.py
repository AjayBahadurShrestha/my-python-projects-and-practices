n = int(input("Enter any positive number: "))
org = n
rev = 0


for _ in range(len(str(n))):
    digit = n % 10
    rev = rev * 10 + digit   
    n = n // 10

if rev == org:
    print("palindrome")
else:
    print("is not palindrome")