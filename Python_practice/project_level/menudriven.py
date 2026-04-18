print('1. Addition')
print('2. Subtraction')
print('3. Multipilcation')
print('4. Division')
print('5. Floor Division')
print('6. Exponential/Power')
print('7. Reminder/mode')
ch =int(input("Enter your choice.."))

match ch:
  case 1:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Addition of {a} and {b} is {a+b}")
  case 2:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Subtraction of {a} and {b} is {a-b}")
  case 3:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Multiplication of {a} and {b} is {a*b}")
  case 4:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Divion of {a} and {b} is {a/b}")
  case 5:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Floor division of {a} and {b} is {a//b}")
  case 6:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Exponential of {a} and {b} is {a**b}")
  case 7:
    a=int(input("Enter 1st number: "))
    b=int(input("Enter 2nd number: "))
    print(f"Reminder of {a} and {b} is {a%b}")
  case __:
    print("Invalid number please put between (1-7)")