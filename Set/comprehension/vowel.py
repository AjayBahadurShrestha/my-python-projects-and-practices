s="missippiiese"
s1=set()
v={'a','e','i','o','u'}
for x in s:
  if x.lower() in v:
    s1.add(x.lower())

  print(f'set of unique vowel:{s1}')