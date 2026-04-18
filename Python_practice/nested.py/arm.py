print("Armstrong numbers between 50 and 200:")
c = 0

for n in range(50, 1001):
 


    l=len(str(n))
    org=n
    arm=0
    while n!=0:
        rem=n%10
        arm=arm+rem**l
        n=n//10
    if(arm==0):
        print(org)
        c=c+1
