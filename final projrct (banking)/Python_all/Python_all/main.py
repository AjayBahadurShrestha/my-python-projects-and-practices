from utils import *
from admin import admin_menu
from staff import staff_menu
from customer import customer_menu

def main():
    initialize_files()
    print()
    line()
    print('*******  WELCOME TO OUR BANKING SYSTEM  *******')
    line()
    print()
    print("Members: ")
    print("Ajay Bahadur Shrestha")
    print("Prabesh Shrestha")
    print("Prashant Ghale")


    input("\nPress Enter key to start")


    while True:
        print("\n==== BANK SYSTEM ====")
        print("1. Admin")
        print("2. Staff")
        print("3. Customer")
        print("4. Exit")

        choice = input("Enter: ")

        if choice == "1":
            attempts = 3
            while attempts > 0:
                u = input("Username: ")
                p = input("Password: ")
                if login("admin.txt", u, p):
                    admin_menu()
                    break
                attempts -= 1
                if attempts > 0:
                    print(f"Invalid Credentials. Attempts remaining: {attempts}")

        elif choice == "2":
            u = input("User_ID: ")
            p = input("Password: ")
            if login("staff.txt", u, p):
                staff_menu()

        elif choice == "3":
            acc = input("Account No: ")
            p = input("Password: ")
            if login_customer("customers.txt", acc, p):
                customer_menu(acc)

        elif choice == "4":
            break
    print()
    line()
    print("==== THANK YOU FOR USING OUR BANKING SERVICE !!! ====")
    line()
    print()
main()