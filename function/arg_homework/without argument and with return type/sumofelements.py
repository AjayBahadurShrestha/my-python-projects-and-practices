#Sum of elements in a list

def sum_of_list():
    lst = [1, 2, 3, 4, 5]
    total = 0
    for num in lst:
        total += num
    return total

print("Sum of list:", sum_of_list())