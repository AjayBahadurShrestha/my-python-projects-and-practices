from random import randint
s=set()
partial_acc_no='21345678'
for x in range(100):
  a,b,c,d,e,f=randint(1,9),randint(1,9),randint(1,9),randint(1,9),randint(1,9),randint(1,9)
  random_no=str(a)+str(b)+str(c)+str(d)+str(e)+str(f)
  account_no=partial_acc_no+random_no
  s.add(int(account_no))

print("Bank Account number: ")
print('**'*30)



 
for x in s:
  print(f'Account number: {x}')
