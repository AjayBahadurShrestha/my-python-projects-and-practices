name="Lbef"

def f1():
  name='Bishal patel'
  print(f'Hello {name} Good Morning!!!')
  print(f'Hello {globals["name"]} Good Morning!!!')

  
def f2():
  name='Ajay Shrestha'
  print(f'Hello {name} Good Morning!!!')
  print(f'Hello {name} Good Morning!!!')

f1()
f2()

