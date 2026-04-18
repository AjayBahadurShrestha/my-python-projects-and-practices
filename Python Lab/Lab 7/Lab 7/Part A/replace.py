# s='I had a cat named amanda when I was little'
# count=0
# for i in s:
#   if i=='a':
#     count+=1
# print(count)


s='I had a cat named amanda when I was little'
count=0
i=0
while i<len(s):
  if s[i]=='a':
    count+=1
  i=i+1
print(count)
