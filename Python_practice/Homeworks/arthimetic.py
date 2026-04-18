num1=int(input("Enter 1st nnumber: "))
num2=int(input("Enter 2nd number: "))
op=input("Enter any airthmetic operators (+,-,*,/,//,**,%): ")

if op=="+":
  print(f"Addition of {num1} and {num2} is {num1+num2}")
elif op=="-":
  print(f"Subtraction of {num1} and {num2} is {num1-num2}")
elif op=="*":
  print(f"Multiplication of {num1} and {num2} is {num1*num2}")
elif op=="/":
  print(f"Division of {num1} and {num2} is {num1/num2}")
elif op=="//":
  print(f"Floor Division of {num1} and {num2} is {num1//num2}")
elif op=="**":
  print(f"The power of {num1} by {num2} is {num1**num2}")
elif op=="%":
  print(f"Modulus of {num1} and {num2} is {num1%num2}")

else:
  print("Invalid input")