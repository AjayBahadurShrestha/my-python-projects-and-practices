# 3.	Program to Reverse internal content of each word.

# 	Eg: 
#          Input: Learning Python is very Easy
#          Output: gninraeL nohtyP si yrev ysaE


s="Learning Python is very Easy"
x=s.split()
k=x[::-1]
j=" ".join(k)
z=j[::-1]

print(z)