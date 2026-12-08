#transaction
class Transaction:
    def __init__(self,transaction_id,amount,category_description,transaction_type,date):
        self.transaction_id=transaction_id
        self.amount=amount
        self.category_description=category_description
        self.transaction_type=transaction_type
        self.date=date
    def display(self):
        print(self.transaction_id)
        print(self.amount)
        print(self.category_description)
        print(self.transaction_type)
        print(self.date)
    def to_dict(self):
        return {
            "transaction_id":self.transaction_id,
            "amount":self.amount,
            "category_description":self.category_description,
            "transaction_type":self.transaction_type,
            "date":self.date
        }