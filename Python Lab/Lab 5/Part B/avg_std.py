# Number of students
n = int(input("Enter number of students: "))

total = 0
count = 0

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    score = int(input(f"Enter exam score of {name}: "))

    if 0 <= score <= 100:
        total += score
        count += 1
    else:
        print("Invalid score! Ignored.")

if count > 0:
    average = total / count
    print("\nClass Average:", average)
else:
    print("\nNo valid scores entered.")