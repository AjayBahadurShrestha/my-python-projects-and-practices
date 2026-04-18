# def avg(*n):
#   print(n)
#   print(type(n))
# avg(10,20,30,40,50)
# avg()
# avg(10)



def avg(*n):
  s=0
  for i in n:
    s=i+s

  average=s/len(n)
  print(f'Average is  {average}')

avg(10,20,30,40,50)

avg(10)



