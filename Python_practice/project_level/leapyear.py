a = int(input("Enter the year : "))

match a:
  case _ if (a%4==0 and a%100!=0) or (a%400==0):
    print(f"The given year {a} is a leap year")
  case _:
    print(f"The given year {a} is not a leap year")
