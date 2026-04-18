# Ajay Bahadur Shrestha
# (Leader )

import os
from datetime import datetime

# =========================
# FILE INITIALIZATION
# =========================

def initialize_files():
    files = ["admin.txt", "staff.txt", "customers.txt", "transactions.txt"]
    for file in files:
        if not os.path.exists(file):
            open(file, "w").close()

# =========================
# LOGIN SYSTEM (COMMON)
# =========================

def login(file, username, password):
    with open(file, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == username and data[-1] == password:
                return True
    return False

# =========================
# ACCOUNT NUMBER GENERATOR
# =========================

def generate_account_number():
    prefix = "1234567"   # First 7 digits fixed

    try:
        with open("customers.txt", "r") as f:
            lines = f.readlines()

            if not lines:
                return prefix + "00001"

            last_line = lines[-1]
            last_acc = last_line.split(",")[0]

            last_number = int(last_acc[-5:])  # last 5 digits
            new_number = str(last_number + 1).zfill(5)

            return prefix + new_number

    except:
        return prefix + "00001"

# =========================
# ===== ADMIN PART =====
# (Assigned to Prashant Ghale )
# =========================

def admin_menu():
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. Create Staff Account")
        print("2. View All Users")
        print("3. Search User")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            create_staff()
        elif choice == "2":
            view_all()
        elif choice == "3":
            search_user()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

def create_staff():
    username = input("Enter staff username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    with open("staff.txt", "a") as f:
        f.write(f"{username},{email},{password}\n")

    print("Staff account created!")

def view_all():
    print("\n--- STAFF ---")
    print(open("staff.txt").read())

    print("\n--- CUSTOMERS ---")
    print(open("customers.txt").read())

def search_user():
    keyword = input("Enter ID or email: ")

    print("\nSearching in Staff...")
    with open("staff.txt", "r") as f:
        for line in f:
            if keyword in line:
                print(line.strip())

    print("\nSearching in Customers...")
    with open("customers.txt", "r") as f:
        for line in f:
            if keyword in line:
                print(line.strip())

# =========================
# ===== STAFF PART =====
# (Assigned to Prabesh Shrestha)
# =========================

def staff_menu():
    while True:
        print("\n--- STAFF MENU ---")
        print("1. Register Customer")
        print("2. Edit Customer")
        print("3. Generate Statement")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            register_customer()
        elif choice == "2":
            edit_customer()
        elif choice == "3":
            generate_statement()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

def register_customer():
    acc_no = generate_account_number()
    name = input("Enter name: ")
    email = input("Enter email: ")
    acc_type = input("Account Type (Savings/Current): ")
    balance = "0"
    password = "1234"

    with open("customers.txt", "a") as f:
        f.write(f"{acc_no},{name},{email},{acc_type},{balance},{password}\n")

    print("Customer registered! Account No:", acc_no)

def edit_customer():
    acc_no = input("Enter account number: ")
    updated = []

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                print("Editing:", data)
                data[2] = input("New Email: ")
                data[3] = input("New Account Type: ")
                updated.append(",".join(data) + "\n")
            else:
                updated.append(line)

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Customer updated!")

def generate_statement():
    acc_no = input("Enter account number: ")
    start = input("Start date (YYYY-MM-DD): ")
    end = input("End date (YYYY-MM-DD): ")

    total_deposit = 0
    total_withdraw = 0

    print("\n--- STATEMENT ---")

    with open("transactions.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                date = data[3]
                if start <= date <= end:
                    print(line.strip())
                    if data[1] == "deposit":
                        total_deposit += float(data[2])
                    else:
                        total_withdraw += float(data[2])

    print("Total Deposit:", total_deposit)
    print("Total Withdraw:", total_withdraw)

# =========================
# ===== CUSTOMER PART =====
# (Ajay's assigned part)
# =========================

def customer_menu(acc_no):
    while True:
        print("\n--- CUSTOMER MENU ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Change Password")
        print("4. Statement")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            deposit(acc_no)
        elif choice == "2":
            withdraw(acc_no)
        elif choice == "3":
            change_password(acc_no)
        elif choice == "4":
            generate_statement()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

def deposit(acc_no):
    amount = float(input("Enter amount: "))
    update_balance(acc_no, amount, "deposit")

def withdraw(acc_no):
    amount = float(input("Enter amount: "))

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                balance = float(data[4])
                acc_type = data[3]

                min_balance = 1000 if acc_type.lower() == "savings" else 1500

                if balance - amount < min_balance:
                    print("Minimum balance violation!")
                    return

    update_balance(acc_no, amount, "withdraw")

def update_balance(acc_no, amount, t_type):
    updated = []

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                if t_type == "deposit":
                    data[4] = str(float(data[4]) + amount)
                else:
                    data[4] = str(float(data[4]) - amount)
            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    with open("transactions.txt", "a") as f:
        f.write(f"{acc_no},{t_type},{amount},{datetime.now().date()}\n")

    print("Transaction successful!")

def change_password(acc_no):
    new_pass = input("Enter new password: ")
    updated = []

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no:
                data[5] = new_pass
            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Password updated!")

# =========================
# MAIN MENU
# =========================

def main():
    initialize_files()

    while True:
        print("\n==== BANK SYSTEM ====")
        print("1. Admin Login")
        print("2. Staff Login")
        print("3. Customer Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            u = input("Username: ")
            p = input("Password: ")
            if login("admin.txt", u, p):
                admin_menu()
            else:
                print("Login failed!")

        elif choice == "2":
            u = input("Username: ")
            p = input("Password: ")
            if login("staff.txt", u, p):
                staff_menu()
            else:
                print("Login failed!")

        elif choice == "3":
            acc = input("Account No: ")
            p = input("Password: ")
            if login("customers.txt", acc, p):
                customer_menu(acc)
            else:
                print("Login failed!")

        elif choice == "4":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")

# =========================
# RUN PROGRAM
# =========================

main()