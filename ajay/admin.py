from utils import *

def admin_menu(admin_username):
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. Create Staff Account")
        print("2. View All Users")
        print("3. Search User")
        print("4. Delete Staff Account")
        print("5. Total Bank Amount")
        print("6. View My Profile")
        print("7. Edit My Profile")
        print("8. Logout")

        choice = input("Enter: ")

        if choice == "1":
            create_staff()

        elif choice == "2":
            view_all_users()

        elif choice == "3":
            search_user()

        elif choice == "4":
            delete_staff()

        elif choice == "5":
            bank_report()
        
        elif choice == "6":
            view_my_profile(admin_username)

        elif choice == "7":
            edit_my_profile(admin_username)
        
        elif choice == "8":
            break
 
        else:
            print("Invalid choice!")


# ****************************
# VIEW MY PROFILE
# ****************************
def view_my_profile(admin_username):
    found = False
    with open("admin.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == admin_username:
                print("\n--- MY PROFILE ---")
                print(f"Username: {data[0]}")
                print(f"Password: {data[1]}")
                found = True
                break
    if not found:
        print("Admin account not found!")


# ****************************
# EDIT MY PROFILE
# ****************************
def edit_my_profile(admin_username):
    lines = []
    found = False
    with open("admin.txt", "r") as f:
        lines = f.readlines()

    for i, line in enumerate(lines):
        data = line.strip().split(",")
        if data[0] == admin_username:
            found = True
            print("\n--- EDIT PROFILE ---")
            print("Leave blank to keep current value.")

            new_username = input(f"Username [{data[0]}]: ") or data[0]
            new_password = input("Password [hidden]: ") or data[1]

            lines[i] = f"{new_username},{new_password}\n"
            break

    if found:
        with open("admin.txt", "w") as f:
            f.writelines(lines)
        print("Profile updated successfully!")
    else:
        print("Admin account not found!")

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
# VIEW ALL USERS
# ****************************
def view_all_users():
    print("\n--- STAFF ---")
    print(open("staff.txt").read())

    print("\n--- CUSTOMERS ---")
    print(open("customers.txt").read())

# **************************
# SEARCH USER (IMPORTANT)
# **************************
def search_user():
    keyword = input("Enter ID or Email: ")

    print("\n--- SEARCH RESULT ---")

    found = False

    # ----------Search in staff------------
    with open("staff.txt", "r") as f:
        for line in f:
            if keyword in line:
                print("STAFF:", line.strip())
                found = True

    # ----------Search in customers------------
    with open("customers.txt", "r") as f:
        for line in f:
            if keyword in line:
                print("CUSTOMER:", line.strip())
                found = True

    if not found:
        print("No user found!")

# Delete staff
def delete_staff():
    username = input("Enter User_ID to delete: ").strip()
    found = False

    with open("staff.txt", "r") as f:
        lines = f.readlines()

    with open("staff.txt", "w") as f:
        for line in lines:
            if line.split(",")[0] != username:
                f.write(line)
            else:
                found = True

    if found:
        print()
        print("Staff deleted successfully!")
    else:
        print()
        print("Staff not found!")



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
                    total += float(data[6])  # Balance is at index 6
                    count += 1
        print()
        print("Total Accounts:", count)
        print("Total Balance in our Bank:", total)
        print()

    except:
        print("Error reading file!")