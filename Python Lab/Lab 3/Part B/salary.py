#6. Accept Basic from an employee and calculate salary of an employee by considering following 
# things. (Grade_pay is double of Basic. DA is 70% of Basic. TA is RM 200. HRA is 20% of 
# Basic.)(Formula for salary = Grade_pay + DA + TA + HRA). 

#DA= Dearness Allowance
#TA= Travel Allowance
#HRA= House Rent Allowance

basic=int(input("Enter employees basic salary: "))
grade=basic*2
DA=(70/100)*basic
TA=200
HRA=(20/100)*basic

salary=grade+DA+TA+HRA

print(f'The total salary of the employee is {salary}')

