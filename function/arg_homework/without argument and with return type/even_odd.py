#Check even or odddef check_even_odd()
def check_even_odd():
    num = 9
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
    print("Number is:", check_even_odd())