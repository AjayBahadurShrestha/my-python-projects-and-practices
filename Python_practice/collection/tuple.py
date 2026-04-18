l=10,20,30,'lbef',True,5+6j
print(l)
print(type(l))
for x in l:
  print(x)

# l[0]=100  Tuple doesnot support change (immutable)
print(l)