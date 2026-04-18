words = ["apple", "sky", "banana", "crypt","lbef","Buddha"]
l=list(filter(lambda s: s[-1].lower() in 'aeiou', words)) 
print(l)