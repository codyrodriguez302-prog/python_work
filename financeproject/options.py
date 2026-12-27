from datetime  import date
class transactions:
    def __init__(self):
        self.transactions=[]

    def add_transaction(self,transaction_type,amount,description,):
        self.transactions.append({"type":transaction_type, "amount":amount, "Description":description, "date":date.today().isoformat()})
    def delete_transaction(self, index,):
        try:
            self.transactions.pop(index - 1)
            return True
        except IndexError:
            print(f"Theres no transaction {index} in your transactions")
            return False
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
            json.dump(self.transactions, file, indent=4)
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
    def display_transactions(self):
        print(self.transactions)
    def display_income(self):
        balance=0
        for data in self.transactions:
            if data["type"]=="income":
                balance+=data["amount"]
        print(balance)
    def display_expenses(self):
        balance=0
        for data in self.transactions:
            if data["type"]=="expence":
                balance+=data["amount"]
        print(f"\n{balance}\n")

def greeding():
    print("="*6,"WElCOME TO YOUR FINANCE APP","="*6)
def menu():
    print("\n Please chose one of the next options")
    print("\n 1.- add a transaccion\n\n 2.- delete a transaccion\n\n 3.-calculate balance\n\n 4.-save data\n\n 5.-load data\n\n 6.-display transaccions\n")
    print("7.- display income\n\n8.-display expences\n\n9.-quit\n")
    try:
        return int(input("choose: "))
    except Exception:
        print("try again")
    
