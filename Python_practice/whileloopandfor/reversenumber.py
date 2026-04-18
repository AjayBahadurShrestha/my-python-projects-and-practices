n= int(input("Enter any positive number: "))
a=n
rev=0
while n>0:
  R=n%10
  rev=rev*10+R
  n= n//10
print(f"reverse number of {a} is {rev}")