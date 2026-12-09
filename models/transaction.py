class Transaction:

    def __init__(self, transaction_id, amount, category,
                 description, transaction_type, date):

        self.transaction_id = transaction_id
        self.amount = amount
        self.category = category
        self.description = description
        self.transaction_type = transaction_type
        self.date = date

    def display(self):

        print(f"ID: {self.transaction_id}")
        print(f"Amount: ₹{self.amount}")
        print(f"Category: {self.category}")
        print(f"Description: {self.description}")
        print(f"Type: {self.transaction_type}")
        print(f"Date: {self.date}")

    def to_dict(self):

        return {
            "transaction_id": self.transaction_id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "transaction_type": self.transaction_type,
            "date": self.date
        }