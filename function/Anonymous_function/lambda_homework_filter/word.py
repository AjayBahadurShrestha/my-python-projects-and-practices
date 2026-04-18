words = ["level", "hello", "racecar", "world"]
l=list(filter(lambda s: s == s[::-1], words)) 
print(l)