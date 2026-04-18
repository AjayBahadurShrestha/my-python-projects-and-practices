from utils import *

def admin_menu():
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. Create Staff Account")
        print("2. View Staff")
        print("3. View Customers")
        print("4. Search User")
        print("5. Delete User")
        print("6. Total Bank Amount")
        print("7. Logout")

        choice = input("Enter: ")

        if choice == "1":
            create_staff()

        elif choice == "2":
            view_staff()

        elif choice == "3":
            view_customers()

        elif choice == "4":
            search_user()

        elif choice == "5":
            delete_user()

        elif choice == "6":
            bank_report()

        elif choice == "7":
            break

        else:
            print("Invalid choice!")

# *************************
# CREATE STAFF
# *************************
def create_staff():
    staff_id = input("Staff ID: ")
    if not staff_id.isalnum() or len(staff_id) < 3:
        print("Invalid ID! Must be at least 3 digits.")
        return False

    u = input("Username: ")
    if len(u) < 3 or not u.isalpha():
        print("Please enter a valid username.")
        return False
    
    e = input("Email: ")
    if "@" not in e or ".com" not in e:
        print("Invalid Email, enter a valid email.")
        return False
    
    p = input("Password: ")
    if len(p) < 7:
        print("Password must be at least 7 characters!")
        return False

    has_letter = any(c.isalpha() for c in p)
    has_digit = any(c.isdigit() for c in p)
    has_special = any(not c.isalnum() for c in p)

    if not has_letter:
        print("Must contain a letter!")
        return False
    if not has_digit:
        print("Must contain a number!")
        return False
    if not has_special:
        print("Must contain a special character!")
        return False

    c = input("Contact no.: ")
    if len(c) != 10 or not c.isdigit() or not c.startswith('9'):
        print("Please enter a valid contact number.")
        return False
    
    a = input("Address: ")
    if not a:
        print("Address required.")
        return False
    
    with open("staff.txt", "a") as f:
        f.write(f"{staff_id},{u},{e},{c},{a},{p}\n")
    
    print("Staff account created!")
    return True

# ****************************
# VIEW STAFF
# ****************************
def view_staff():
    print("\n--- STAFF LIST ---")
    lines = open("staff.txt").readlines()
    if not lines:
        print("No staff found.")
        return
    print(f"{'ID':<10} {'Username':<15} {'Email':<25} {'Contact':<12} {'Address':<15}")
    print("-" * 80)
    for line in lines:
        if line.strip():
            data = line.strip().split(",")
            print(f"{data[0]:<10} {data[1]:<15} {data[2]:<25} {data[3]:<12} {data[4]:<15}")

# ****************************
# VIEW CUSTOMERS
# ****************************
def view_customers():
    print("\n--- CUSTOMER LIST ---")
    lines = open("customers.txt").readlines()
    if not lines:
        print("No customers found.")
        return
    print(f"{'Account No':<15} {'Name':<15} {'Email':<25} {'Contact':<12} {'Type':<10} {'Balance':<10}")
    print("-" * 90)
    for line in lines:
        if line.strip():
            data = line.strip().split(",")
            print(f"{data[0]:<15} {data[1]:<15} {data[2]:<25} {data[3]:<12} {data[4]:<10} {data[5]:<10}")

# **************************
# SEARCH USER (IMPORTANT)
# **************************
def search_user():
    print("\n--- SEARCH USER ---")
    print("1. Search Staff")
    print("2. Search Customer")

    choice = input("Enter: ")

    if choice == "1":
        search_staff()
    elif choice == "2":
        search_customer()
    else:
        print("Invalid choice!")

def search_staff():
    keyword = input("Enter Staff ID or Email: ")
    print("\n--- STAFF SEARCH RESULT ---")
    found = False

    with open("staff.txt", "r") as f:
        for line in f:
            if keyword in line:
                data = line.strip().split(",")
                print(f"ID: {data[0]} | Username: {data[1]} | Email: {data[2]} | Contact: {data[3]} | Address: {data[4]}")
                found = True

    if not found:
        print("No staff found!")

def search_customer():
    keyword = input("Enter Account No or Email: ")
    print("\n--- CUSTOMER SEARCH RESULT ---")
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            if keyword in line:
                data = line.strip().split(",")
                print(f"Account No: {data[0]} | Name: {data[1]} | Email: {data[2]} | Contact: {data[3]} | Type: {data[4]} | Balance: {data[5]}")
                found = True

    if not found:
        print("No customer found!")

# **************************
# DELETE USER
# **************************
def delete_user():
    print("\n--- DELETE USER ---")
    print("1. Delete Staff")
    print("2. Delete Customer")

    choice = input("Enter: ")

    if choice == "1":
        delete_staff()
    elif choice == "2":
        delete_customer()
    else:
        print("Invalid choice!")

def delete_staff():
    username = input("Enter Staff ID to delete: ").strip()
    found = False

    lines = open("staff.txt", "r").readlines()

    with open("staff.txt", "w") as f:
        for line in lines:
            if line.strip() and line.split(",")[0] == username:
                found = True
            else:
                f.write(line)

    if found:
        print()
        print("Staff deleted successfully!")
    else:
        print()
        print("Staff not found!")

def delete_customer():
    acc_no = input("Enter Account Number to delete: ").strip()
    found = False

    lines = open("customers.txt", "r").readlines()

    with open("customers.txt", "w") as f:
        for line in lines:
            if line.strip() and line.split(",")[0] == acc_no:
                found = True
            else:
                f.write(line)

    if found:
        print()
        print("Customer deleted successfully!")
    else:
        print()
        print("Customer not found!")

############################
# BANK REPORT
############################
def bank_report():
    total = count = 0

    try:
        with open("customers.txt", "r") as f:
            for line in f:
                if line.strip():
                    data = line.strip().split(",")
                    total += float(data[5])  # FIXED INDEX
                    count += 1
        print()
        print("Total Accounts:", count)
        print("Total Balance in our Bank:", total)
        print()

    except:
        print("Error reading file!")