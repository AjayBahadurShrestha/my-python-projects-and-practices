# 2. Write a Python program to
# a. Display ' I am a good boy/girl but my parents always scold me'.
# b. Count the length of this string.
# c. Slice this string up to '[ am a good boy/girl'
# d. Find the word 'parents 'and replace with 'lecturers'
# e. Concatenate 'because I just pretend to be good, HAHAHA'
# f.Display 'good' in upper case
# g. Display "HAHAHA' in lower case

d='I am a good boy but my parents always scold me'
l=len(d)
s=d[2:16]
r=d.replace('parents','lecturers')
p=d+' '+'because I just pretend to be good, HAHAHA'
u=d[:7]+d[7:12].upper()+d[12:]
o=p[:-6] + p[-6:].lower()

print(d)
print(s)
print(l)
print(r)
print(p)
print(u)
print(o)