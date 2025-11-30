def main():
    print("=== Welcome to Paola Bank ATM ===")

    # Simple in-memory "database" of accounts
    accounts = {
        "123456": {"pin": "1111", "balance": 500.0, "name": "Checking Account"},
        "654321": {"pin": "2222", "balance": 1200.0, "name": "Savings Account"},
    }

    # --- LOGIN PHASE ---
    account_number = input("Enter your account number: ").strip()
    if account_number not in accounts:
        print("Account not found. Exiting.")
        return

    pin = input("Enter your PIN: ").strip()
    if pin != accounts[account_number]["pin"]:
        print("Incorrect PIN. Exiting.")
        return

    account = accounts[account_number]
    print(f"\nHello! You are logged into: {account['name']}")
    print("You can now perform operations.\n")

    # --- MAIN MENU LOOP ---
    while True:
        print("\nPlease choose an option:")
        print("1) Check balance")
        print("2) Deposit money")
        print("3) Withdraw money")
        print("4) Exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            print(f"Your current balance is: ${account['balance']:.2f}")

        elif choice == "2":
            try:
                amount = float(input("Enter deposit amount: "))
                if amount <= 0:
                    print("Deposit amount must be positive.")
                else:
                    account["balance"] += amount
                    print(f"Deposited ${amount:.2f}. New balance: ${account['balance']:.2f}")
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "3":
            try:
                amount = float(input("Enter withdrawal amount: "))
                if amount <= 0:
                    print("Withdrawal amount must be positive.")
                elif amount > account["balance"]:
                    print("Insufficient funds.")
                else:
                    account["balance"] -= amount
                    print(f"Withdrew ${amount:.2f}. New balance: ${account['balance']:.2f}")
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "4":
            print("Thank you for using Paola Bank ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
