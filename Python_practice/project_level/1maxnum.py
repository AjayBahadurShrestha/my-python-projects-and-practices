import sys

num1 = int(sys.argv[1])
num2 = int(sys.argv[2])
num3 = int(sys.argv[3])

match (num1, num2, num3):
  case _ if num1>num2 and num1>num3:
    print(num1)
  case _ if num2>num1 and num2>num3:
    print(num2)
  case _ if num3>num1 and num3>num2:
    print(num3)
  case _:
    print("unexpected error")
