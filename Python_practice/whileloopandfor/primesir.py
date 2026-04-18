n=int(input("Enter any number: "))
prime='yes'
i=2
while i<n//2:
  if n%i==0:
    prime='no' 
    break
  i=i+1
if prime=='yes':
  print(f'{n} is a prime number')
else:
  print(f'{n} is not a prime number')