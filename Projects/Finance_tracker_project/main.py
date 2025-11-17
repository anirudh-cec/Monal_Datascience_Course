from tracker.create_csv import FileCreation
from tracker.transaction import Transaction



class Finance_tracker:
    def __init__(self):
        pass

    def welcome_screen(self):
        print(f"!!!  Welcome to Financial Tracker Application")
        inp1 = int(input("1. Enter 1 to add transaction \n2. Enter 2 to get the financial report \n3. Enter anything to exit "))
        
        if inp1 == 1:
            print(f"CSV will be created in the default path {FileCreation.DEFAULT_PATH}")
            file_csv = FileCreation(filename="data.csv")
            file_csv.create_csv()
            transaction = Transaction()
            transaction.start_transaction()
            


__name__ = "__main__"
a = Finance_tracker()
a.welcome_screen()