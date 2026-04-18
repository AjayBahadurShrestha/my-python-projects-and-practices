import sys

num1 = int(sys.argv[1])

match num1:
    case 0:
        print("Undefined")
    case _ if num1 % 2 == 0:
        print("Even number:", num1)
    case _ if num1 % 2 == 1:
        print("Odd number:", num1)
    case _:
        print("Null")
