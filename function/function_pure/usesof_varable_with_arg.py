# def avg(**n):
#   print(n)
#   print(type(n))
# avg(a=10,b=20,c=30)


# def avg(**n):
#   s=0
#   for i in n.values():
#     s=s+i
#   average=s/len(n)
#   print(f'Average is {average}')

# avg(a=10,b=20,c=30)

def avg(**n):
  s=0
  for i,j in n.items():
    s=s+j
  average=s/len(n)
  print(f'Average is {average}')

avg(a=10,b=20,c=30)


