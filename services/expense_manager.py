from models.transaction import Transaction

class ExpenseManager:
    def __init__(self):
        self.transactions=[]
    def add_transaction(self,transaction):
        self.transactions.append(transaction)
    def view_transaction(self):
        for transaction in self.transactions:
            transaction.display()
        
    def calculate_income(self):
        income=0
        for transaction in self.transactions:
            if transaction.transaction_type=="Income":
                income+=transaction.amount
        return income
    def calculate_expense(self):
        expense=0
        for transaction in self.transactions:
            if transaction.transaction_type=="Expense":
                expense+=transaction.amount
        return expense
    def calculate_balance(self):
        return self.calculate_income()-self.calculate_expense()
        