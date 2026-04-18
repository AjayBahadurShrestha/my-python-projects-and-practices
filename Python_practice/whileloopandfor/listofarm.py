n= int(input("Enter any positive number: "))
l=len(str(n))
org=n
arm=0

while n!=0:
  rev=n%10
  arm=arm+rev**l
  n=n//10
if(arm==org):
  print("armstrong number")
else:
  print("isnot armstrong number")
