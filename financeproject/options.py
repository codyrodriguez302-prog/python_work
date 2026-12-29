from datetime  import date
class transactions:
    def __init__(self):
        self.transactions=[]

    def add_transaction(self,transaction_type,amount,description,):
        self.transactions.append({"type":transaction_type, "amount":amount, "description":description, "date":date.today().isoformat()})
    def delete_transaction(self, index,):
        if 1<= index:
            try:
                self.transactions.pop(index - 1)
                return True
            except IndexError:
                print(f"Theres no transaction {index} in your transactions")
                return False
        print(f"transaccion number {index} does not exist")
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
                for index,transaccion in enumerate(self.transactions,start=1):
                    print(f"{index} | {transaccion["type"]} | {transaccion["amount"]} | {transaccion["description"]} | {transaccion["date"]}\n")
        except FileNotFoundError:
            print("sorry you dont have any transactions saved")
        except json.JSONDecodeError as e:
            print(f"Corrupted file: {e.msg} at {e.lineno} at {e.colno}")
            return False
    def display_transactions(self):
        for index,transaccion in enumerate(self.transactions,start=1):
            print(f"{index} | {transaccion["type"]} | {transaccion["amount"]} | {transaccion["description"]} | {transaccion["date"]}\n")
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
    def edit_transaccion(self,):
        try:
            aks1=int(input("which transaccion would you like to edit:  "))
        except ValueError, IndexError:
            print("thats not a valin transaccion")
            return False
        ask2=input("what would you like to eddit on that transaccion(type, amount, description): ")
        valid=["type","amount","description"]
        if ask2 not  in valid:
            print("thats not an option please try again")
        try:
            edit=self.transactions[aks1 - 1]
        except IndexError:
            print("that transaccion does not exist")
            return False
        if aks1<=0:
            print("transaccion 0 does not exist")
            return False
        if ask2 not in edit:
            print("invalid")
            return False
        if ask2=="amount":
            try:
                edit[ask2]=int(input("add what you would like to replace this with"))
            except ValueError:
                print("thats not a number")
                return False
        else:
            edit[ask2]=input("add what you would like to replace this with")            
        return True


def greeding():
    print("="*6,"WElCOME TO YOUR FINANCE APP","="*6)
def menu():
    print("\n Please chose one of the next options")
    print("\n 1.- add a transaccion\n\n 2.- delete a transaccion\n\n 3.-calculate balance\n\n 4.-save data\n\n 5.-load data\n\n 6.-display transaccions\n")
    print("7.- display income\n\n8.-display expences\n\n9.-edit transaccions\n\n10,-quit\n")
    try:
        return int(input("choose: "))
    except Exception:
        print("try again")
    
