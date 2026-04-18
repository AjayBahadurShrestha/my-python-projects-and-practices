def square(n):
  return n**2



l=[1,2,3,4,5,6,7,8,9,10]
a=list(map(square,l))
print(f'old list{l}')
print(f'new list{a}')