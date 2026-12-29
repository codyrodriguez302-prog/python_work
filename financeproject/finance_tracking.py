from options import *
if __name__=="__main__":
    track=transactions()
    greeding()
    while True:
        choise=menu()
        match choise:
            case 1:
                while True:
                    choise1=input("Please Write the type of transaction(income or expence): ")
                    options=["income","expence"]
                    if choise1.strip().lower() not in options:
                        print("sorry thats not an option, you can only write 'income' or 'expence'")
                    else:
                        break
                choise2=float(input("now please insert the amount: "))
                choise3=input("Please provide a one word description possible: ")
                track.add_transaction(choise1.strip().lower(),choise2,choise3)
                print(f"\ntransaction {choise1, choise2 } has been added correctly")
            case 2:
                while  True:
                    try:
                        choise1=float(input("please provite the number of the transaction you would like to delete: "))
                        break
                    except ValueError: 
                        print("thats not a valid number,please try again")
                try:
                    valid=track.delete_transaction(int(choise1))
                    if valid==True:
                        print(f"Transaction number {choise1} has been deleted succesfully")
                    else:
                        print(f"Transaccion delete was unsussesfull")
                except IndexError:
                    print(f"transaccion number {choise1} does not exist, or is invalid")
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
                print(f"\nhere is the amount made\n")
                track.display_income()
            case 8:
                print(f"\nhere is the amount expended\n")
                track.display_expenses()
            case 9:
                track.edit_transaccion()
            case 10:
                choise1=input("would you like to save your transaccions?(y/n): ").strip().lower()
                if choise1=="y":
                    track.save_data()
                    print("understood, hope to see you soon")
                    break
                else:
                    print("understood, hope to see you soon")
                    break