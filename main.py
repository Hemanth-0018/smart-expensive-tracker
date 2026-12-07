from models.transaction import Transaction
from services.expense_manager import ExpenseManager
manager = ExpenseManager()

t1 = Transaction(101, 20000, "Salary", "Income", "07-12-2026")
t2 = Transaction(102, 500, "Food", "Expense", "07-12-2026")
t3 = Transaction(103, 5000, "Freelancing", "Income", "07-12-2026")
t4 = Transaction(104, 1000, "Shopping", "Expense", "07-12-2026")

manager.add_transaction(t1)
manager.add_transaction(t2)
manager.add_transaction(t3)
manager.add_transaction(t4)

print("Total Income:", manager.calculate_income())
print("Total Expense:", manager.calculate_expense())
print("Current Balance:", manager.calculate_balance())