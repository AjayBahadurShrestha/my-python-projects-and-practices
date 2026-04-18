from datetime import datetime
from random import randint
from utils import *

############################
# VALIDATIONS
############################
def is_valid_name(name):
    if name.replace(" ", "").isalpha():
        return True
    print("Invalid name! Use letters only.")
    return False

def is_valid_email(email):
    if email.endswith("@gmail.com"):
        return True
    print("Invalid email! Must end with @gmail.com")
    return False

def is_valid_password(password):
    if len(password) < 7:
        print("Password must be at least 7 characters!")
        return False

    if not any(c.isalpha() for c in password):
        print("Must contain a letter!")
        return False
    if not any(c.isdigit() for c in password):
        print("Must contain a number!")
        return False
    if not any(not c.isalnum() for c in password):
        print("Must contain a special character!")
        return False

    return True

############################
# DATE VALIDATION
############################
def is_valid_date(date):
    try:
        d = datetime.strptime(date, "%Y-%m-%d")
        if d > datetime.now():
            print("Future date not allowed!")
            return False
        return True
    except:
        print("Invalid date format! Use YYYY-MM-DD")
        return False

############################
# GENERATE ACCOUNT NUMBER
############################
def generate_account_number():
    prefix = "1234567"
    
    existing_accounts = set()

    # Read existing account numbers
    with open("customers.txt", "r") as f:
        for line in f:
            existing_accounts.add(line.split(",")[0])

    # Generate random unique account number
    while True:
        random_no = ""
        for i in range(5):
            random_no += str(randint(0, 9))
        
        acc = prefix + random_no

        if acc not in existing_accounts:
            return acc

############################
# STAFF MENU
############################
def staff_menu():
    while True:
        title("STAFF MENU")
        print("1. Register Customer")
        print("2. Edit Customer")
        print("3. Delete Customer")
        print("4. View Customers")
        print("5. Search Customer")
        print("6. Generate Statement")
        print("7. Reset Password")
        print("8. Logout")
        sub_line()

        choice = input("Enter: ")

        if choice == "1":
            register_customer()
        elif choice == "2":
            edit_customer()
        elif choice == "3":
            delete_customer()
        elif choice == "4":
            view_customers()
        elif choice == "5":
            search_customer()
        elif choice == "6":
            generate_statement()
        elif choice == "7":
            reset_password()
        elif choice == "8":
            break
        else:
            print("Invalid choice!")

############################
# REGISTER CUSTOMER
############################
def register_customer():
    acc = generate_account_number()

    while True:
        name = input("Name: ")
        if is_valid_name(name):
            break

    while True:
        email = input("Email: ")
        if is_valid_email(email):
            break

    while True:
        phone = input("Phone: ")
        if phone.isdigit() and len(phone) == 10 and phone.startswith("9"):
            break
        print("Invalid phone!")

    while True:
        acc_type = input("Type (savings/current): ").lower()
        if acc_type in ["savings", "current"]:
            break

    while True:
        password = input("Password: ")
        if is_valid_password(password):
            break

    with open("customers.txt", "a") as f:
        f.write(f"{acc},{name},{email},{phone},{acc_type},0,{password}\n")

    print("Account Created:", acc)

############################
# EDIT CUSTOMER
############################
def edit_customer():
    acc_no = input("Account Number: ")
    updated = []
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == acc_no:
                found = True

                while True:
                    name = input("New Name: ")
                    if is_valid_name(name):
                        data[1] = name
                        break

                while True:
                    email = input("New Email: ")
                    if is_valid_email(email):
                        data[2] = email
                        break

                while True:
                    phone = input("New Phone: ")
                    if phone.isdigit() and len(phone) == 10:
                        data[3] = phone
                        break

            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Updated!" if found else "Not found!")

############################
# DELETE CUSTOMER
############################
def delete_customer():
    acc_no = input("Account Number: ")
    updated = []
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            if line.startswith(acc_no + ","):
                found = True
                continue
            updated.append(line)

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Deleted!" if found else "Not found!")

############################
# VIEW CUSTOMERS
############################
def view_customers():
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                print(line.strip())
    except:
        print("No data found!")

############################
# SEARCH CUSTOMER
############################
def search_customer():
    key = input("Account No: ")
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if key == data[0]:
                print("Found:", line.strip())
                found = True

    if not found:
        print("Not found!")

############################
# RESET PASSWORD
############################
def reset_password():
    acc_no = input("Account Number: ")

    while True:
        new_pass = input("New Password: ")
        if is_valid_password(new_pass):
            break

    updated = []
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == acc_no:
                data[6] = new_pass   # FIXED INDEX
                found = True

            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Password reset!" if found else "Not found!")

############################
# GENERATE STATEMENT
############################
def generate_statement():
    acc = input("Account Number: ")

    #  Account format check
    if not is_valid_account_number(acc):
        return

    #  Account existence check
    if not account_exists(acc):
        print("Account not found!")
        return

    start = input("Start Date (YYYY-MM-DD): ")
    end = input("End Date (YYYY-MM-DD): ")

    #  Date validation
    if not is_valid_date(start) or not is_valid_date(end):
        return

    if start > end:
        print("Start date cannot be after end date!")
        return

    td = 0
    tw = 0
    found = False

    print("\n==============================")
    print("       ACCOUNT STATEMENT      ")
    print("==============================")
    print(f"Account No : {acc}")
    print(f"From       : {start}")
    print(f"To         : {end}")
    print("------------------------------")
    print(f"{'Type':<10}{'Amount':<12}{'Date & Time'}")
    print("------------------------------")

    try:
        with open("transactions.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                if len(data) < 4:
                    continue  # skip bad lines

                full_dt = data[3]
                date = full_dt.split(" ")[0]

                if data[0] == acc and start <= date <= end:
                    found = True
                    print(f"{data[1]:<10}{data[2]:<12}{full_dt}")

                    if data[1] == "deposit":
                        td += float(data[2])
                    elif data[1] == "withdraw":
                        tw += float(data[2])

        if not found:
            print("No transactions found in this period.")

        print("------------------------------")
        print(f"{'Total Deposit':<20}: {td}")
        print(f"{'Total Withdraw':<20}: {tw}")
        print("==============================")

    except FileNotFoundError:
        print("Transaction file not found!")

