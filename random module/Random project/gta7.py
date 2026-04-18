import random

money = 100
wanted_level = 0
health = 100

print("=" * 40)
print("        WELCOME TO GTA VII (Mini Edition)")
print("=" * 40)

def show_status():
    print("\n--- STATUS ---")
    print(f"Money: ${money}")
    print(f"Wanted Level: {wanted_level}")
    print(f"Health: {health}")
    print("-" * 20)

while health > 0:
    show_status()
    print("\nChoose an action:")
    print("1. Steal a Car")
    print("2. Rob a Store")
    print("3. Work a Job")
    print("4. Hide from Police")
    print("5. Quit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\nYou attempt to steal a car...")
        if random.randint(1, 10) > 3:
            print("Success! You stole the car and sold it.")
            money += 500
            wanted_level += 1
        else:
            print("You got caught while stealing!")
            health -= 20
            wanted_level += 2

    elif choice == "2":
        print("\nYou try to rob a store...")
        if random.randint(1, 10) > 5:
            print("Robbery successful!")
            money += 1000
            wanted_level += 2
        else:
            print("The store owner fought back!")
            health -= 30
            wanted_level += 3

    elif choice == "3":
        print("\nYou worked legally and earned money.")
        money += 200
        if wanted_level > 0:
            wanted_level -= 1

    elif choice == "4":
        print("\nYou try to hide from the police...")
        if random.randint(1, 10) > 4:
            print("You successfully escaped!")
            wanted_level = 0
        else:
            print("Police found you!")
            health -= 25

    elif choice == "5":
        print("Thanks for playing GTA VII!")
        break

    else:
        print("Invalid choice!")

    if wanted_level >= 5:
        print("\n🚨 MAX WANTED LEVEL! Police attack you!")
        health -= 40

if health <= 0:
    print("\nYou died. Game Over.")
