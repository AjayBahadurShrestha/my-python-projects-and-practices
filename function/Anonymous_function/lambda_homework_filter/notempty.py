nested = [[1], [], [2, 3], []]
l=list(filter(lambda x: len(x) > 0, nested)) 
print(l)
