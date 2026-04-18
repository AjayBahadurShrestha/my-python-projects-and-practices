from utils import *
from admin import admin_menu
from staff import staff_menu
from customer import customer_menu

def main():
    initialize_files()
    print()
    print('************WELCOME TO BANKING SYSTEM****************')
    input("\nEnter any key to start")

    while True:
        print("\n==== BANK SYSTEM ====")
        print("1. Admin")
        print("2. Staff")
        print("3. Customer")
        print("4. Exit")

        choice = input("Enter: ")

        if choice == "1":
            u = input("Username: ")
            p = input("Password: ")
            if login("admin.txt", u, p):
                admin_menu()

        elif choice == "2":
            u = input("Username: ")
            p = input("Password: ")
            if login("staff.txt", u, p):
                staff_menu()

        elif choice == "3":
            acc = input("Account No: ")
            p = input("Password: ")
            if login("customers.txt", acc, p):
                customer_menu(acc)

        elif choice == "4":
            break

main()