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
        print("6. Logout")
        utils.sub_line()

        choice = input("Enter your choice: ")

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
            print("\nLogout successful.\n")
            break

        else:
            print("\nInvalid choice. Please try again.\n")

# =========================
# GET CUSTOMER DATA
# =========================
def get_customer(acc_no):
    try:
        with open("customers.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")
                if data[0] == acc_no:
                    return data
    except FileNotFoundError:
        print("Customer file not found.")
    return None

# =========================
# CHECK BALANCE
# =========================
def check_balance(acc_no):
    data = get_customer(acc_no)

    if data:
        utils.title("ACCOUNT BALANCE")
        print(f"Account No : {acc_no}")
        print(f"Balance    : {data[4]}")
        utils.line()
    else:
        print("Account not found.")

# =========================
# UPDATE BALANCE (LOCAL)
# =========================
def update_balance_local(acc_no, amount, t_type):
    updated = []

    try:
        with open("customers.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                if data[0] == acc_no:
                    if t_type == "deposit":
                        data[4] = str(float(data[4]) + amount)
                    elif t_type == "withdraw":
                        data[4] = str(float(data[4]) - amount)

                updated.append(",".join(data) + "\n")

        with open("customers.txt", "w") as f:
            f.writelines(updated)

        # Save transaction
        with open("transactions.txt", "a") as f:
            f.write(f"{acc_no},{t_type},{amount},{datetime.now().date()}\n")

    except Exception as e:
        print("Error updating balance:", e)

# =========================
# DEPOSIT
# =========================
def deposit(acc_no):
    try:
        amount = float(input("Enter amount to deposit: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        data = get_customer(acc_no)
        if not data:
            print("Account not found.")
            return

        old_balance = float(data[4])

        utils.title("DEPOSIT")
        print(f"Old Balance : {old_balance}")

        update_balance_local(acc_no, amount, "deposit")

        new_balance = float(get_customer(acc_no)[4])

        print(f"Deposited   : {amount}")
        print(f"New Balance : {new_balance}")
        utils.line()

    except ValueError:
        print("Please enter a valid number.")

# =========================
# WITHDRAW
# =========================
def withdraw(acc_no):
    try:
        amount = float(input("Enter amount to withdraw: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        data = get_customer(acc_no)
        if not data:
            print("Account not found.")
            return

        balance = float(data[4])
        acc_type = data[3]

        # Minimum balance rule
        min_balance = 1000 if acc_type.lower() == "savings" else 1500

        if balance - amount < min_balance:
            print("Withdrawal denied. Minimum balance requirement not maintained.")
            return

        utils.title("WITHDRAWAL")
        print(f"Old Balance : {balance}")

        update_balance_local(acc_no, amount, "withdraw")

        new_balance = float(get_customer(acc_no)[4])

        print(f"Withdrawn   : {amount}")
        print(f"New Balance : {new_balance}")
        utils.line()

    except ValueError:
        print("Please enter a valid number.")

# =========================
# CHANGE PASSWORD
# =========================
def change_password(acc_no):
    new_pass = input("Enter new password: ")

    if len(new_pass) < 4:
        print("Password must be at least 4 characters.")
        return

    updated = []

    try:
        with open("customers.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                if data[0] == acc_no:
                    data[5] = new_pass

                updated.append(",".join(data) + "\n")

        with open("customers.txt", "w") as f:
            f.writelines(updated)

        print("Password updated successfully.")

    except FileNotFoundError:
        print("Customer file not found.")

# =========================
# DATE VALIDATION
# =========================
def is_valid_date(date):
    try:
        d = datetime.strptime(date, "%Y-%m-%d")
        return d.date() <= datetime.now().date()
    except ValueError:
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
    found = False

    utils.title("ACCOUNT STATEMENT")
    print(f"Account No : {acc_no}")
    print(f"From       : {start}")
    print(f"To         : {end}")
    utils.sub_line()

    print(f"{'Type':<12}{'Amount':<12}{'Date':<15}")
    utils.sub_line()

    try:
        with open("transactions.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                if data[0] == acc_no:
                    date = data[3]

                    if start <= date <= end:
                        found = True
                        print(f"{data[1]:<12}{data[2]:<12}{date:<15}")

                        if data[1] == "deposit":
                            total_deposit += float(data[2])
                        else:
                            total_withdraw += float(data[2])

        if not found:
            print("No transactions found in this period.")

        utils.sub_line()
        print(f"{'Total Deposit':<20}: {total_deposit}")
        print(f"{'Total Withdraw':<20}: {total_withdraw}")
        utils.line()

    except FileNotFoundError:
        print("Transaction file not found.")