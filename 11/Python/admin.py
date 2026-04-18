from utils import *

def admin_menu():
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. Create Staff Account")
        print("2. View All Users")
        print("3. Search User")
        print("4.Delete Staff Account")
        print("5. Logout")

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
            break
 
        else:
            print("Invalid choice!")

# *************************
# CREATE STAFF
# *************************
def create_staff():
    u = input("Username: ")
    e = input("Email: ")
    p = input("Password: ")
    c=input("Contact no. :")
    a=input("Address: ")
    

    if len(u) < 3 or not u.isalpha():
        print("Please enter a valid username..")
        return

    if "@" not in e or ".com" not in e:
        print("Invalid Email, Enter a valid email"); 
        return
    if len(p) < 6 or not any(c.isalpha() for c in p) or not any(c.isdigit() for c in p):
        print("Password must be at least 6 characters and include letters and numbers"); 
        return
    if len(c) == 10 or not u.isdigit() or not c.startswith('98'):
        print("Please enter a valid contact")
        return
    if not a: 
        print("Address required"); return

    with open("staff.txt", "a") as f:
        f.write(f"{u},{e},{p},{a},{c}\n")

    print("Staff account created!")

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
    username = input("Enter username to delete: ").strip()
    found = False

    lines = open("staff.txt", "r").readlines()
    f = open("staff.txt", "w")

    for line in lines:
        if line.split(",")[0] != username:
            f.write(line)
        else:
            found = True

    f.close()

    if found:
        print()
        print("Staff deleted successfully!")
    else:
        print()
        print("Staff not found!")
