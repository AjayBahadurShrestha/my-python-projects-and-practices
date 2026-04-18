# 1. Write a program that accepts a variable length of arguments and print the value. Hint: use 
# function 

def print_values(*a):
    for value in a:
        print(value)

print_values(10, 20, 30)
print_values("Ajay", "Nepal", 2026)