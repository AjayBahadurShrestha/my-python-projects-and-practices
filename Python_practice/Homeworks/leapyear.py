# A year is a leap year if:

# It is divisible by 4, and
# It is not divisible by 100, unless like 1900 isnot a leap year
# It is also divisible by 400.for century year

a=int(input("Enter the year : "))

if (a%4==0 and a%100!=0) or (a%400==0):
  print(f"The given year {a} is a leap year")

else:
  print(f"The given year {a} isnot a leap year")