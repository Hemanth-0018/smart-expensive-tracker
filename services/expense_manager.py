from datetime import datetime
from models.transaction import Transaction
class ExpenseManager:
    def __init__(self):
        self.transactions = []

    # Generate unique transaction ID
    def generate_id(self):
        if not self.transactions:
            return 1

        return max(
            transaction.transaction_id
            for transaction in self.transactions
        ) + 1

    # Add transaction
    def add_transaction(self, amount, category, description, transaction_type):

        transaction_id = self.generate_id()
        date = datetime.now().strftime("%Y-%m-%d")

        transaction = Transaction(
            transaction_id,
            amount,
            category,
            description,
            transaction_type,
            date
        )

        self.transactions.append(transaction)

        print("Transaction added successfully!")

    # View all transactions
    def view_transaction(self):

        if not self.transactions:
            print("No transactions found!")
            return

        for transaction in self.transactions:
            transaction.display()

    # Calculate total income
    def calculate_income(self):

        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "Income"
        )

    # Calculate total expenses
    def calculate_expense(self):

        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "Expense"
        )

    # Calculate remaining balance
    def calculate_balance(self):

        return self.calculate_income() - self.calculate_expense()

    # Delete transaction using ID
    def delete_transaction(self, transaction_id):

        for index, transaction in enumerate(self.transactions):

            if transaction.transaction_id == transaction_id:
                del self.transactions[index]
                print("Transaction deleted successfully!")
                return

        print("Transaction ID not found!")

    # Search transactions by category
    def search_by_category(self, category):

        results = [
            transaction
            for transaction in self.transactions
            if transaction.category.lower() == category.lower()
        ]

        if not results:
            print("No transactions found in this category!")
            return

        for transaction in results:
            transaction.display()

    # Sort transactions by amount (highest to lowest)
    def sort_by_amount(self):

        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: transaction.amount,
            reverse=True
        )

        for transaction in sorted_transactions:
            transaction.display()