import sys

num1=int(sys.argv[1])


if num1==0:
  print("Undefined")
elif num1%2 ==0:
  print("Even number:",num1)
elif num1%2 ==1:
  print("Odd number:",num1)
else :
  print("Null")

