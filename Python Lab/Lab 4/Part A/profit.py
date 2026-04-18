# 4. Write a program to display profit or loss in trading of an item. 
# Sample input/output: 
# Enter selling price: 20 
# Enter buying price:19 
# You have profit in trading of this item 

sell=int(input("Enter the selling price of an item: "))
buy=int(input("Enter the buying price of an item: "))

if sell-buy>0:
  print(f"You have profit")

else:
  print(f"You have loss")