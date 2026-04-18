#2. Check if the number enter is a positive number, negative number or zero. 

num=int(input("Enter any number: "))

if num>0:
  print(f"The given number {num} is positive ")

elif num==0:
  print(f"The given number is {num}")

elif num<0:
  print(f"The given number {num} is negative")

else:
  print(f"Invalid number")
