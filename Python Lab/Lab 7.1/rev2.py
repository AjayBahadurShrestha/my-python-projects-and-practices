# 2.	Program to Reverse order of words of string

# 	Eg: 
#          Input: Learning Python is very Easy
#          Output: Easy very is Python Learning

s='Learning Python is very Easy'
p=s.split()
k=p[::-1]
j=" ".join(k)


print(j)