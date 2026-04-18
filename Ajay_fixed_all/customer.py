from utils import *
import utils
from datetime import datetime

# =========================
# CUSTOMER MENU
# =========================
def customer_menu(acc_no):
    while True:
        utils.title("CUSTOMER MENU")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change Password")
        print("5. View Statement")
        print("6. Feedback")
        print("7. Logout")
        utils.sub_line()

        choice = input("Enter: ")

        if choice == "1":
            check_balance(acc_no)

        elif choice == "2":
            deposit(acc_no)

        elif choice == "3":
            withdraw(acc_no)

        elif choice == "4":
            change_password(acc_no)

        elif choice == "5":
            generate_statement(acc_no)

        elif choice == "6":
            feedback(acc_no)

        elif choice == "7":
            print("Logout successful.")
            break

        else:
            print("Invalid choice. Please try again.")


# =========================
# GET CUSTOMER DATA BY ACCOUNT NUMBER
# =========================
def get_customer(acc_no):
    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[1] == acc_no:  # <-- Lookup by Account No
                return data
    return None


# =========================
# CHECK BALANCE
# =========================
def check_balance(acc_no):
    data = get_customer(acc_no)
    if data:
        utils.title("ACCOUNT BALANCE")
        print(f"Account No : {acc_no}")
        print(f"Balance    : {data[6]}")  # Balance index
        utils.line()
    else:
        print("Account not found.")


# =========================
# UPDATE BALANCE
# =========================
def update_balance_local(acc_no, amount, t_type):
    updated = []

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[1] == acc_no:  # <-- Account No lookup
                if t_type == "deposit":
                    data[6] = str(float(data[6]) + amount)
                else:
                    data[6] = str(float(data[6]) - amount)
            updated.append(",".join(data) + "\n")

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    # Save transaction
    with open("transactions.txt", "a") as f:
        f.write(f"{acc_no},{t_type},{amount},{datetime.now().date()}\n")


# =========================
# DEPOSIT
# =========================
def deposit(acc_no):
    amount = input("Enter amount to deposit: ")

    if not amount.replace(".", "", 1).isdigit():
        print("Invalid input.")
        return

    amount = float(amount)
    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    data = get_customer(acc_no)
    if not data:
        print("Account not found.")
        return

    old_balance = float(data[6])
    utils.title("DEPOSIT")
    print(f"Old Balance : {old_balance}")

    update_balance_local(acc_no, amount, "deposit")

    new_data = get_customer(acc_no)
    new_balance = float(new_data[6])

    print(f"Deposited   : {amount}")
    print(f"New Balance : {new_balance}")
    utils.line()


# =========================
# WITHDRAW
# =========================
def withdraw(acc_no):
    amount = input("Enter amount to withdraw: ")

    if not amount.replace(".", "", 1).isdigit():
        print("Invalid input.")
        return

    amount = float(amount)
    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    data = get_customer(acc_no)
    if not data:
        print("Account not found.")
        return

    balance = float(data[6])        # Balance index
    acc_type = data[5]              # Account type index
    min_balance = 1000 if acc_type.lower() == "savings" else 1000

    if balance - amount < min_balance:
        print("Withdrawal denied. Minimum balance not maintained. Minimum balance must be 1000")
        return

    utils.title("WITHDRAWAL")
    print(f"Old Balance : {balance}")

    update_balance_local(acc_no, amount, "withdraw")

    new_data = get_customer(acc_no)
    new_balance = float(new_data[6])

    print(f"Withdrawn   : {amount}")
    print(f"New Balance : {new_balance}")
    utils.line()


# =========================
# CHANGE PASSWORD
# =========================
def change_password(acc_no):
    old_pass = input("Enter old password: ")

    updated = []
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[1] == acc_no:  # Account No lookup
                found = True
                if data[7] != old_pass:  # Password index
                    print("Incorrect old password.")
                    return

                new_pass = input("Enter new password: ")

                if len(new_pass) < 7:
                    print("Password must be at least 7 characters!")
                    return
                if not any(c.isalpha() for c in new_pass):
                    print("Must contain a letter!")
                    return
                if not any(c.isdigit() for c in new_pass):
                    print("Must contain a number!")
                    return
                if not any(not c.isalnum() for c in new_pass):
                    print("Must contain a special character!")
                    return

                data[7] = new_pass  # update password

            updated.append(",".join(data) + "\n")

    if not found:
        print("Account not found.")
        return

    with open("customers.txt", "w") as f:
        f.writelines(updated)

    print("Password updated successfully.")


# =========================
# DATE VALIDATION
# =========================
def is_valid_date(date):
    try:
        d = datetime.strptime(date, "%Y-%m-%d")
        return d.date() <= datetime.now().date()
    except:
        return False


# =========================
# STATEMENT
# =========================
def generate_statement(acc_no):
    start = input("Enter start date (YYYY-MM-DD): ")
    end = input("Enter end date (YYYY-MM-DD): ")

    if not is_valid_date(start) or not is_valid_date(end):
        print("Invalid or future date.")
        return

    if start > end:
        print("Start date cannot be after end date.")
        return

    total_deposit = 0
    total_withdraw = 0

    utils.title("ACCOUNT STATEMENT")
    print(f"{'Type':<12}{'Amount':<12}{'Date':<15}")
    utils.sub_line()

    with open("transactions.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == acc_no and start <= data[3] <= end:
                print(f"{data[1]:<12}{data[2]:<12}{data[3]:<15}")
                if data[1] == "deposit":
                    total_deposit += float(data[2])
                else:
                    total_withdraw += float(data[2])

    utils.sub_line()
    print(f"Total Deposit : {total_deposit}")
    print(f"Total Withdraw: {total_withdraw}")
    utils.line()


# =========================
# FEEDBACK
# =========================
def feedback(acc_no):
    found = False

    with open("customers.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[1] == acc_no:  # Account No lookup
                found = True
                name = data[2]  # Name index
                break

    if not found:
        print("Account not found.")
        return

    fb = input("Enter your feedback: ")
    if fb.strip() == "":
        print("Feedback cannot be empty.")
        return

    with open("feedback.txt", "a") as f:
        f.write(f"{acc_no},{name},{fb}\n")

    print("Thank you for your feedback!")