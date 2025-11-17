import os

class ModifyCSV:
    def __init__(self):
        self.filename = "/Users/anirudh/Downloads/DataScience Course/Projects/Finance_tracker_project/data/data.csv"
        # Write header only if file does not exist or is empty
        if not os.path.exists(self.filename) or os.path.getsize(self.filename) == 0:
            with open(self.filename, "w") as file:
                file.write("Type,Amount\n")
    
    def addition(self,amount,income_type):
        with open(self.filename, "a") as file:
            file.write(f"{income_type},{amount}\n")
    

    def sub(self,amount,income_type):
        with open(self.filename, "a") as file:
            file.write(f"{income_type},{amount}\n")