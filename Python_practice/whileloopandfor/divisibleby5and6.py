i=1
c=0
while i<=500:
  if i%5==0 and i%6==0:
    print(i)
    c=c+1
  i=i+1
print(f"Total no of number divisible by 5 and 6 is {c}")
