#3. Find the largest numbers between 3 numbers. 

a,b,c=[int(x) for x in (input("Enter any 3 numbers : ")).split( )]

if a>b and a>c:
  print(f"The largest number between the 3 numbers is {a}" )
elif b>c and b>a:
    print(f"The largest number between the 3 numbers is {b}" )
else:
     print(f"The largest number between the 3 numbers is {c}" )


