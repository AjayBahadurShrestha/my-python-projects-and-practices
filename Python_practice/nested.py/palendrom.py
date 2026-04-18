print("Palindrome numbers between 50 and 200:")
count = 0

for num in range(50, 201):
    temp = num
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10

    if num == rev:
        print(num)
        count += 1

print("Total palindrome numbers:", count)
