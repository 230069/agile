
balance = 5000
pin = 1234

entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    print("\nWelcome to ATM")
    
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Choose an option: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice == 2:
            amount = int(input("Enter deposit amount: "))
            balance += amount
            print("Amount deposited successfully.")
            print("New balance:", balance)

        elif choice == 3:
            amount = int(input("Enter withdrawal amount: "))
            if amount <= balance:
                balance -= amount
                print("Please collect your cash.")
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance.")

        elif choice == 4:
            print("Thank you for using ATM. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

else:
    print("Incorrect PIN. Access denied.")
def multiply(a, b):
    return a * b
def subtract(x, y):
    return x - y

print("Product:", multiply(5, 3))

print("Difference:", subtract(10, 4))