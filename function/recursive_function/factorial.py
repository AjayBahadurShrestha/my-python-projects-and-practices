def factorail(n):
  if n==1:
    return 1
  else:
    result=n*factorail(n-1)
    return result
  
f=factorail(5)
print(f'factorial is {f}')