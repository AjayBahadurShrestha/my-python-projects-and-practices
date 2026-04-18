def mark(total):
    return total

def average(total, count):
    return total / count

def grade(avg):
    if avg >= 80:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 70:
        return "B+"
    elif avg >= 65:
        return "B"
    elif avg >= 60:
        return "C+"
    elif avg >= 55:
        return "C"
    elif avg >= 50:
        return "C-"
    elif avg >= 40:
        return "D"
    else:
        return "F"
    
def display(name, tp, total, avg, grade_value):
    print("Name:", name)
    print("TP Number:", tp)
    print("Total Marks:", total)
    print("Percentage:", avg)
    print("Grade:", grade_value)

student_name = input("Enter student name: ")
tp_number = input("Enter TP number: ")
subjects = int(input("Enter number of subjects: "))
total = 0

i = 1
while i <= subjects:
    m = int(input(f"Enter mark {i}: "))
    total += m
    i += 1

total_marks = mark(total)
avg_marks = average(total_marks, subjects)
grade_value = grade(avg_marks)

display(student_name, tp_number, total_marks, avg_marks, grade_value)