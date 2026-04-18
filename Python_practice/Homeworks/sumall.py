import sys

# num=(int(sys.argv[1:]))  {This is wrong cause you can't convert whole string into integer you have to do it one by one}
num=[int (x) for x in (sys.argv[1:])]
total=sum(num)

print("The sum of all number is",total)