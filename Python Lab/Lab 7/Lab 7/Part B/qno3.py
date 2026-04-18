# 3. Write a Python program to split a given string on hash symbol and display each substring.
# a. Given string = "Magic#Mirror#on#the#wall,#who#is#the#fairest#one#of#all?"

s="Magic#Mirror#on#the#wall,#who#is#the#fairest#one#of#all?"
p=s.split("#")
j=" ".join(p)
print(j)