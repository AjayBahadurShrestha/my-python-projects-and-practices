def iseven(n):
  if n%2==0:
    return True
  else:
    return False
  


l=[1,2,3,4,5,6,7,8,9,10]
l1=list(filter(iseven,l))
l2=tuple(filter(iseven,l))
print(f"Old list: {l}")
print(f"New list: {l1}")
print(f"New list: {l2}")