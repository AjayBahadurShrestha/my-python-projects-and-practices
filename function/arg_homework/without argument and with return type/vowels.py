#Count vowels in a string

def count_vowels():
    s = "Python"
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count

print("Number of vowels:", count_vowels())