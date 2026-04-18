# 5.	Program to merge the characters of two string into a single string by taking characters alternatively

# 	Eg: 
#          Input: Ravi and Teja
#          Output: RTaevjia


s1 = "Ravi"
s2 = "Teja"

i = 0
j = 0
result = ""   

while i < len(s1) or j < len(s2):
    if i < len(s1):
        result = result + s1[i]
        i = i + 1
    
    if j < len(s2):
        result = result + s2[j]
        j = j + 1

print(f"Merged string: {result}")


