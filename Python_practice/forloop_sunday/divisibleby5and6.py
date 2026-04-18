c = 0
for i in range(1, 501):   
    if i % 5 == 0 and i % 6 == 0:
        print(i)
        c += 1

print(f"Total no of numbers divisible by 5 and 6 is {c}")