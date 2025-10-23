# ATM Simulation System

# Step 1: Store account information
accounts = {
    "12345": {"pin": "1111", "balance": 5000},
    "67890": {"pin": "2222", "balance": 3000}
}

# Step 2: Login
print("==== Welcome to ATM ====")
account_number = input("Enter your account number: ")

if account_number in accounts:
    pin = input("Enter your PIN: ")
    if pin == accounts[account_number]["pin"]:
        print("Login successful.\n")
        # Step 3: Menu loop
        while True:
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            
            choice = input("Choose an option: ")

            if choice == "1":
                print(f"Your balance is: {accounts[account_number]['balance']}")

            elif choice == "2":
                amount = float(input("Enter amount to deposit: "))
                accounts[account_number]["balance"] += amount
                print("Deposit successful.")

            elif choice == "3":
                amount = float(input("Enter amount to withdraw: "))
                if amount <= accounts[account_number]["balance"]:
                    accounts[account_number]["balance"] -= amount
                    print("Withdrawal successful.")
                else:
                    print("Insufficient funds.")

            elif choice == "4":
                print("Thank you for using our ATM.")
                break

            else:
                print("Invalid option. Try again.\n")
    else:
        print("Incorrect PIN.")
else:
    print("Account not found.")
