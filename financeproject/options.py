class transactions:
    def __init__(self):
        self.transactions=[]
    def add_transaction(self,transaction_type,amount):
        self.transactions.append({"type":transaction_type, "amount":amount})
    def delete_transaction(self, index,):
        try:
            self.transactions.pop(index)
        except IndexError:
            print(f"Theres no transaction {index} in your transactions")
    def calculate_balance(self,):
        balance=0
        for transaction in self.transactions:
            if transaction["type"]=="income":
                balance+=transaction["amount"]
            elif transaction["type"]=="expence":
                balance-= transaction["amount"]
        return balance
    def save_data(self):
        import json
        from pathlib import Path
        dt=Path(__file__).resolve().parent / "data.json"
        with open(dt, "w") as file:
            json.dump(self.transactions, file)
    def load_data(self):
        import json
        try:
            from pathlib import Path
            dt=Path(__file__).resolve().parent / "data.json"
            with open(dt,"r") as file:
                self.transactions=json.load(file)
                return self.transactions
        except FileNotFoundError:
            print("sorry you dont have any transactions saved")
def greeding():
    print("="*6,"WElCOME TO YOUR FINANCE APP","="*6)
def menu():
    print("\n Please chose one of the next options")
    print("\n 1.- add a transaccion\n\n 2.- delete a transaccion\n\n 3.-calculate balance\n\n 4.-save data\n\n 5.-load data\n\n 6.-quit\n")
    try:
        return int(input("choose: "))
    except Exception:
        print("try again")
    
