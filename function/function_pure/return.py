def average(a,b,c):
  s=a+b+c
  avg=s/3
  return avg,s

  #print(f'Average is {avg}')
a,s=average(10,20,30)
b,s1=average(100,101,102)
print(f'Avg={a} Sum is {s}')
print(f'Avg={b} Sum is {s1}')