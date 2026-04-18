n= int(input("Enter any positive number: "))

org=n

arm=0

while n!=0:
  rev=n%10
  arm=arm+rev**3
  n=n//10
if(arm==org):
  print("armstrong number")
else:
  print("isnot armstrong number")
