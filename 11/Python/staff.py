from utils import *
from datetime import datetime

def staff_menu():
    while True:
        print("\n--- STAFF MENU ---")
        print("1. Register Customer")
        print("2. Edit Customer")
        print("3. Generate Statement")
        print("4. Logout")

        choice = input("Enter: ")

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

####################
# REGISTER CUSTOMER
####################
def register_customer():
    acc = generate_account_number()
    name = input("Name: ")
    email = input("Email: ")
    acc_type = input("Type (Savings/Current): ")

    with open("customers.txt", "a") as f:
        f.write(f"{acc},{name},{email},{acc_type},0,1234\n")

    print("Account Created:", acc)
    print("Default Password: 1234")

####################
# EDIT CUSTOMER
####################
def edit_customer():
    acc_no = input("Enter Account Number: ")
    updated = []

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == acc_no:
                print("Editing Customer:", data)

                # Cannot change ID and Name
                data[2] = input("New Email: ")
                data[3] = input("New Account Type: ")

                updated.append(",".join(data) + "\n")
            else:
                updated.append(line)

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Customer updated!")

####################
# GENERATE STATEMENT
####################
def generate_statement():
    acc_no = input("Enter Account Number: ")
    start = input("Start Date (YYYY-MM-DD): ")
    end = input("End Date (YYYY-MM-DD): ")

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

    print("\nTotal Deposit:", total_deposit)
    print("Total Withdraw:", total_withdraw)