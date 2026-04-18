data = ["hello", "", "world", "", " "]
l=list(filter(lambda s: s.strip() != "", data)) 
print(l)