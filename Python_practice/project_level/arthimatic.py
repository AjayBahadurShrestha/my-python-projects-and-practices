num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
op = input("Enter any arithmetic operator (+,-,*,/,//,**,%) : ")

match op:
    case '+':
        print(f"Addition of {num1} and {num2} is {num1 + num2}")
    case '-':
        print(f"Subtraction of {num1} and {num2} is {num1 - num2}")
    case '*':
        print(f"Multiplication of {num1} and {num2} is {num1 * num2}")
    case '/':
        print(f"Division of {num1} and {num2} is {num1 / num2}")
    case '//':
        print(f"Floor Division of {num1} and {num2} is {num1 // num2}")
    case '**':
        print(f"The power of {num1} by {num2} is {num1 ** num2}")
    case '%':
        print(f"Modulus of {num1} and {num2} is {num1 % num2}")
    case _:
        print("invalid input bro 😅")
