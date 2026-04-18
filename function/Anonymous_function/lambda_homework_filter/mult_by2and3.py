nums = [6, 12, 14, 18, 20]
l=list(filter(lambda x: x % 2 == 0 and x % 3 == 0, nums)) 
print(l)
