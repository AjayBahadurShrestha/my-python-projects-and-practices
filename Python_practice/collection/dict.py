l={10:20,
   20:30,
   'name':'lbef',
   'age': 30
   }
print(l)
print(type(l))
for x,y in l.items():
  print(x," ",y)

l[10]=56
print(l)
