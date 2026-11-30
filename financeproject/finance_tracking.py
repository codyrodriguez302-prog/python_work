from options import *
if __name__=="__main__":
    track=transactions()
    greeding()
    while True:
        choise=menu()
        if choise==1:
            choise1=input("Please Write the type of transaction(income or expence): ")
            choise2=int(input("now please insert the amount: "))
            track.add_transaction(choise1,choise2)
            print(f"\ntransaction {choise1, choise2 } has been added correctly")
        elif choise==2:
            choise1=int(input("please provite the number of the transaction you would like to delete: "))
            track.delete_transaction(choise1)
            print(f"Transaction number {choise1} has been deleted succesfully")
        elif choise==3:
            print(f"understood, here is your balanse {track.calculate_balance()}")
        elif choise==4:
            print(f"saving transactions")
            track.save_data()
            print("data saved correctly")
        elif choise==5:
            print("here is your transaction history")
            print(track.load_data())
        elif choise==6:
            print("understood, hope to see you soon")
            break
        
