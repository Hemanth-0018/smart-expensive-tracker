from services.expense_manager import ExpenseManager

manager = ExpenseManager()
manager.load_transaction()

def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number!")


def add_income():

    amount = get_amount()

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    manager.add_transaction(
        amount, category, description, "Income"
    )


def add_expense():

    amount = get_amount()

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    manager.add_transaction(
        amount, category, description, "Expense"
    )


def main():

    while True:

        print("\n==== SMART EXPENSE TRACKER ====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. View Balance")
        print("5. Delete Transaction")
        print("6> Search by category")
        print("7 Sort Transcations")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            manager.view_transaction()

        elif choice == "4":
            print("Total Income:", manager.calculate_income())
            print("Total Expenses:", manager.calculate_expense())
            print("Remaining Balance:", manager.calculate_balance())

        elif choice == "5":
            try:
                transaction_id=int(input("Enter transaction ID: "))
                manager.delete_transaction(transaction_id)
            except ValueError:
                print("Enter a valid transaction ID!")
        
        elif choice == "6":
            category = input("Enter category: ").strip()
            manager.search_by_category(category)
        
        elif choice == "7":
            manager.sort_by_amount()
        elif choice =="8":
            print("Thank you for using Smart Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()