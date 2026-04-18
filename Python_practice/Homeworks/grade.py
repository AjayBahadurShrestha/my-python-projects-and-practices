science=int(input("Enter the marks of science: "))
health=int(input("Enter the marks of health: "))
math=int(input("Enter the marks of math: "))
english=int(input("Enter the marks of english: "))
Account=int(input("Enter the marks of Account: "))

a=(science+health+math+english+Account)/5
print(f"The total avg score you got is {a} out of 100")

if a>=90 and a<100:
  print("You got A+")
elif a>=85 and a<90:
  print("You got A")
elif a>=80 and a<85:
  print("You got B+")
elif a>=75 and a<80:
  print("You got B")
elif a>=70 and a<75:
  print("You got C+")
elif a>=65 and a<70:
  print("You got C")
elif a>=60 and a<65:
  print("You got D+")
elif a>=55 and a<60:
  print("You got D")
elif a>=50 and a<55:
  print("You got E+")
elif a<50:
  print("You are fail try hard next time")
else:
  print("Invalid Marking")