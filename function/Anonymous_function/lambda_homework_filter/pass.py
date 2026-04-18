scores = [("Math", 40), ("English", 75), ("Science", 55)]
l=list(filter(lambda x: x[1] >= 50, scores)) 
print(l)