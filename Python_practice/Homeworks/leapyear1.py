c = 0

print("Leap years from 2000 to 3000:")

for year in range(2000, 3001):
   
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year)
        c += 1

print("Total leap years:", c)