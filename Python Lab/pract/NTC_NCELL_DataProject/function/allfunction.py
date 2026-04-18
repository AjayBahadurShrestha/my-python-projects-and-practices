def decoration():
  print()
  print(f"Welcome to our data/voice pack services")
  print("__")*30
  print()

def mainmenu():
  print(f"1. All Time data Pack ")
  print(f"2. Reccuring Pack ")
  print(f"3. SMS Pack ")
  print(f"4. Unlimited Facebook/Youtube Pack ")
  print(f"5. Exit")
  print()
  choice=int(input("Enter your choice? : "))
  if choice==1:
    alltimedatapack()
  elif choice==2:
    reccuringpack()
  elif choice==3:
    smspack()
  elif choice==4:
    unlimitedfy()
  elif choice==5:
    print("Thank you for using our application")
    

def alltimedatapack():
  pass
def reccuringpack():
  pass
def smspack():
  pass
def unlimitedfy():
  pass