# #. Convert the program design for Question 1, 5 and 6 from previous Lab 2 – Problem Solving 
# Control Structure lab exercise.  


#  1. Using a for loop, asks the user to enter a number, and prints a countdown from the 
# number entered by the user to zero. 


num=int(input("Enter a number: "))
for x in range(num,-1,-1):
  print(x)

