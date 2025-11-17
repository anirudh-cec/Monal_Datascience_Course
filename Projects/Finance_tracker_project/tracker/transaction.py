from tracker.utils import ModifyCSV
class Transaction:
    def __init__(self):
        self.income_type = None
        self.amount=0
        


    def start_transaction(self):
        print("!!! Please enter the Details !!!")
        self.income_type = input("Enter the type of (Income or Expenditure): ").lower()
        #print(self.income_type)
        if self.income_type == "income":
            self.amount = float(input("Enter the amount: "))
            self.income()
        elif self.income_type == "expenditure":
            self.amount = float(input("Enter the amount: "))
            self.expenditure()


    def income_expenditure(self):
        #income_or_exp = input("Enter the type of transaction (Income or Expenditure): ").lower()
        self.income()

    def income(self):
        #amount = float(input("Enter the amount: "))
        csv = ModifyCSV()
        print(self.income_type)
        csv.addition(self.amount,self.income_type)
        print(f"Income of {self.amount} added successfully")

    def expenditure(self):
        #amount = float(input("Enter the amount: "))
        csv = ModifyCSV()
        print(self.income_type)
        csv.sub(self.amount,self.income_type)
        print(f"Income of {self.amount} added successfully")



    
