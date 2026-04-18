# #6. Write a Python program to determine whether the age is above 12 years old. If the age is 
# above 12, then ticket = 20, otherwise ticket = 10. Display ticket. 


age = int(input("Enter age: "))

if age > 12:
    ticket = 20
else:
    ticket = 10

print(f"Age: {age}")
print(f"Ticket price: {ticket}")