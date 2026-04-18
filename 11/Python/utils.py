import os
from datetime import datetime

def initialize_files():
    files = ["admin.txt", "staff.txt", "customers.txt", "transactions.txt"]
    for file in files:
        if not os.path.exists(file):
            open(file, "w").close()

def login(file, username, password):
    attempts = 3

    while attempts > 0:
        with open(file, "r") as f:
            for line in f:
                data = line.strip().split(",")
                if data[0] == username and data[-1] == password:
                    return True

        attempts -= 1
        if(attempts <1):
            print("Invalid Credentials.Returning to main menu.....")
        else:
            print("Invalid Credentials.Try again.....")
        if attempts > 0:
            username = input("Username: ")
            password = input("Password: ")

    return False

def generate_account_number():
    prefix = "1234567"
    try:
        with open("customers.txt", "r") as f:
            lines = f.readlines()
            if not lines:
                return prefix + "00001"
            last_acc = lines[-1].split(",")[0]
            last_number = int(last_acc[-5:])
            return prefix + str(last_number + 1).zfill(5)
    except:
        return prefix + "00001"
        








# =========================
# DESIGN UTILITIES
# =========================
def line():
    print("=" * 50)

def sub_line():
    print("-" * 50)

def title(text):
    line()
    print(text.center(50))
    line()

def section(text):
    print("\n" + text)
    sub_line()


    
    