#3. Accept 2 input values from user and do arithmetic operation. (+, -, *, /, %).

(a,b)= [int(x) for x in input("Enter any two numbers: ") .split( )]

print(f"The sum of {a} and {b} is {a+b}")
print(f"The subtraction of {a} and {b} is {a-b}")
print(f"The multiplication of {a} and {b} is {a*b}")
print(f"The division of {a} and {b} is {a/b}")
print(f"The modulus of {a} and {b} is {a%b}")