from options import *
if __name__=="__main__":
    track=transactions()
    greeding()
    while True:
        choise=menu()
        match choise:
            case 1:
                choise1=input("Please Write the type of transaction(income or expence): ")
                choise2=int(input("now please insert the amount: "))
                choise3=input("Please provide a one word description possible: ")
                track.add_transaction(choise1,choise2,choise3)
                print(f"\ntransaction {choise1, choise2 } has been added correctly")
            case 2:
                choise1=int(input("please provite the number of the transaction you would like to delete: "))
                track.delete_transaction(choise1)
                print(f"Transaction number {choise1} has been deleted succesfully")
            case 3:
                print(f"understood, here is your balanse {track.calculate_balance()}")
            case 4:
                print(f"saving transactions")
                track.save_data()
                print("data saved correctly")
            case 5:
                print("here is your transaction history")
                print(track.load_data())
            case 6:
                print("here is your transaccion history:")
                track.display_transactions()
            case 7:
                track.display_income()
            case 8:
                track.display_expenses()
            case 9:
                print("understood, hope to see you soon")
                break
