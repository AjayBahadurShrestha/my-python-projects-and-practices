l=[1,2,3,4,5,6]
s={x**2 for x in l}
s1={x**2 for x in l if x%2!=0}
print(s)
print(s1)