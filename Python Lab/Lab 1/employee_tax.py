#Calculate employee income tax based on the following formula: 
# Tax = 0.25 * (monthly income * 11 – number of kids * 450)
#Your program will display the name of the employee and amount of tax on the screen. 


name=input("Please enter your name: " )
income=eval(input("Enter the monthly income: "))
kids=eval(input("Enter the number of kids: "))

Tax = 0.25*(income*11-kids*450)


  

print(name)
print(f"The income tax based on the given formula is {Tax}")

