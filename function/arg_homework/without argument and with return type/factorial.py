#Find factorial of a number

def factorial():
    n = 5
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print("Factorial:", factorial())