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
    # Generate a unique Customer ID
    cust_id = "CUST" + str(randint(1000, 9999))
    
    # Generate a random unique account number
    acc_no = generate_account_number()

    # Get user inputs
    while True:
        name = input("Name: ")
        if is_valid_name(name):
            break

    while True:
        email = input("Email: ")
        if is_valid_email(email):
            break

    while True:
        phone = input("Phone Number: ")
        if phone.isdigit() and len(phone) == 10 and phone.startswith("9"):
            break
        print("Invalid phone! Must be 10 digits and start with 9.")

    while True:
        acc_type = input("Type (savings/current): ").lower()
        if acc_type in ["savings", "current"]:
            break

    while True:
        password = input("Password: ")
        if is_valid_password(password):
            break

    # Save to file: cust_id, acc_no, name, email, phone, acc_type, balance, password
    with open("customers.txt", "a") as f:
        f.write(f"{cust_id},{acc_no},{name},{email},{phone},{acc_type},0,{password}\n")

    print("Account Created!")
    print("Customer ID:", cust_id)
    print("Account Number:", acc_no)

############################
# EDIT CUSTOMER
############################
def edit_customer():
    acc_no = input("Enter ID (Account Number): ")
    updated = []
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == acc_no:
                found = True
                print("Customer Found:", line.strip())

                while True:
                    name = input("Change Name: ")
                    if is_valid_name(name):
                        data[1] = name
                        break

                while True:
                    email = input("Change Email: ")
                    if is_valid_email(email):
                        data[2] = email
                        break

                while True:
                    phone = input("Change Phone Number: ")
                    if phone.isdigit() and len(phone) == 10 and phone.startswith("9"):
                        data[3] = phone
                        break
                    print("Invalid phone! Must be 10 digits and start with 9.")

            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Customer Updated!" if found else "ID not found!")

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
    f = open("customers.txt", "r")
    lines = f.readlines()
    f.close()

    if len(lines) == 0:
        print("No customer data found!")
        return

    # Print header
    print(f"{'ID':<10} {'Account':<12} {'Name':<15} {'Email':<25} {'Phone':<12} {'Type':<8} {'Balance':<8}")
    print("-"*90)

    # Print each customer
    for line in lines:
        data = line.strip().split(",")
        print(f"{data[0]:<10} {data[1]:<12} {data[2]:<15} {data[3]:<25} {data[4]:<12} {data[5]:<8} {data[6]:<8}")

############################
# SEARCH CUSTOMER
############################
def search_customer():
    cust_id = input("Enter Customer ID: ")
    found = False

    try:
        with open("customers.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if cust_id == data[0]:  # first column = cust_id
                    print("Customer Found:")
                    print(line.strip())
                    found = True
                    break
    except FileNotFoundError:
        print("Customer file not found!")
        return

    if not found:
        print("Customer ID not found!")

############################
# RESET PASSWORD
############################
def reset_password():
    cust_id = input("Enter Customer ID: ")
    old_pass = input("Enter Old Password: ")

    updated = []
    found = False
    correct_old_pass = False

    # Read all customer data
    f = open("customers.txt", "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        data = line.strip().split(",")

        if data[0] == cust_id:  # search by Customer ID
            found = True
            if data[7] == old_pass:  # password is at index 7
                while True:
                    new_pass = input("Enter New Password: ")
                    if new_pass == old_pass:
                        print("New password cannot be the same as old password!")
                        continue
                    if is_valid_password(new_pass):
                        data[7] = new_pass
                        correct_old_pass = True
                        break
            else:
                print("Old password is incorrect!")

        updated.append(",".join(data) + "\n")

    if not found:
        print("Customer ID not found!")
        return

    # Write updated data back to file
    f = open("customers.txt", "w")
    f.writelines(updated)
    f.close()

    if correct_old_pass:
        print("Password updated successfully!")
############################
# GENERATE STATEMENT
############################
def generate_statement():
    cust_id = input("Enter Customer ID: ")

    # Find the account number for this customer
    acc_no = None
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if cust_id == data[0]:
                    acc_no = data[1]  # second column = account number
                    break
    except FileNotFoundError:
        print("Customer file not found!")
        return

    if acc_no is None:
        print("Customer ID not found!")
        return

    start = input("Start Date (YYYY-MM-DD): ")
    end = input("End Date (YYYY-MM-DD): ")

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
    print(f"Customer ID : {cust_id}")
    print(f"Account No  : {acc_no}")
    print(f"From        : {start}")
    print(f"To          : {end}")
    print("------------------------------")
    print(f"{'Type':<10}{'Amount':<12}{'Date & Time'}")
    print("------------------------------")

    try:
        with open("transactions.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if len(data) < 4:
                    continue
                full_dt = data[3]
                date = full_dt.split(" ")[0]

                if data[0] == acc_no and start <= date <= end:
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
