#3. Write a PYTHON program to find smallest of three numbers. 


a,b,c= [int(x) for x in input("Enter any 3 number: ").split( )]

if a<b and a<c:
  print(f"The smallest number of three numbers is {a}")
elif b<a and b<c:
    print(f"The smallest number of three numbers is {b}")
else:
   print(f"The smallest number of three numbers is {c}")