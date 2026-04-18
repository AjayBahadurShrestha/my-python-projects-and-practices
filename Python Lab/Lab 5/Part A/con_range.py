# 6. Guess if the number that user enter is in a range or not. 

num=int(input("Enter any number from 0 to 10:"))

guess=False
for x in range(0,11):
  if x==num:
    guess=True
    break
if guess:
  print("Your number is in the range")
else:
  print("Your number isnot in the range")