# 3. Write a program to create a function named employee() using the following conditions: 
# a. Program should accept the employee’s name and salary and display both. 
# b. If the salary is missing in the function call, then assign default value 9000 to salary.


def employee(name, salary=9000):   
    
    print(f'Employee name: {name} \nSalary: {salary}')

# Function calls
employee("Kaushal", 6000)   
employee("Sita")           