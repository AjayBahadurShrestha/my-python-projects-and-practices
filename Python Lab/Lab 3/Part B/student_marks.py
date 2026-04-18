#5. Accept 5 subject marks from student and calculate the total and percentage(average) of a student 
# for a semester and display it. 

science= int(input("Enter the marks of science: "))
math= int(input("Enter the marks of math: "))
english= int(input("Enter the marks of english: "))
health= int(input("Enter the marks of health: "))
social= int(input("Enter the marks of social: "))

total=(science+math+english+health+social)

average= total/5


print(f"The total marks obtain from all subject is {total} \nThe average marks obtain by the student is {average} ")