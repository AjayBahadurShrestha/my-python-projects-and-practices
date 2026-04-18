#2. Based on the following table, write a program that determines if your score will pass the exam.

# Less than 50 
# You failed 
# Other 
# You passed 

marks=int(input("Enter your marks: "))

if marks<50:
  print("You failed")

else:
  print("You passed")