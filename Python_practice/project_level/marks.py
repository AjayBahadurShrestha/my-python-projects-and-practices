science=int(input("Enter the marks of science: "))
health=int(input("Enter the marks of health: "))
math=int(input("Enter the marks of math: "))
english=int(input("Enter the marks of english: "))
account=int(input("Enter the marks of Account: "))

a=(science+health+math+english+account)/5
print(f"The total avg score you got is {a} out of 100")

match a:
  case _ if (a>=80 and a<100):
      print("You got Distinction")
  case _ if (a>=60 and a<80):
      print("You got 1st division")
  case _ if (a>=50 and a<60):
      print("You got 2nd division")
  case _ if (a>=40 and a<50):
      print("You got 3rd division")
  case _ if (a<40):
      print("You are fail")
  case _:
      print("invalid number")
