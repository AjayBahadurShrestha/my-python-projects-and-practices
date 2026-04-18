#6. Guess if the number that user enter is in a range or not.


x=int(input("Enter any number: "))
for i in range(0,11):
  if x==i :
    print(f"The entered number {x} is in the range (0 to 10)")
    break
    
else:
    print(f"The entered number {x} isnot in the range (0 to 10)")