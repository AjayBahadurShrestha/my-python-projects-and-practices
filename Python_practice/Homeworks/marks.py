science=int(input("Enter the marks of science: "))
health=int(input("Enter the marks of health: "))
math=int(input("Enter the marks of math: "))
english=int(input("Enter the marks of english: "))
Account=int(input("Enter the marks of Account: "))

a=(science+health+math+english+Account)/5
print(f"The total avg score you got is {a} out of 100")

if (a>=80 and a<100):
  print("You got Distinction")
elif (a>=60 and a<80):
  print("You got 1st division")
elif (a>=50 and a<60):
  print("You got 2st division")
elif (a>=40 and a<50):
  print("You got 3st division")
elif (a<40):
  print("You are fail")
else:
  print("invalid number")
