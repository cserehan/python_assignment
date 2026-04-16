"""LA2:
Create a Menu Driven program for showing details of a Bank Account by implementaing different functions for the
following:
a) Display the current Balance
b) Mechanism to Deposit an amount
c) Mechanism to Withdraw an amount
"""

# Menu Driven Bank Account Program

balance = 0.0

def display_balance():
    print("Current Balance:", balance)

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance += amount
        print("Amount deposited.")
    else:
        print("Invalid amount.")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient balance.")
    elif amount <= 0:
        print("Invalid amount.")
    else:
        balance -= amount
        print("Amount withdrawn.")

while True:
    print("\n--- BANK MENU ---")
    print("1. Display Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        display_balance()
    elif choice == '2':
        deposit()
    elif choice == '3':
        withdraw()
    elif choice == '4':
        break
    else:
        print("Invalid choice")