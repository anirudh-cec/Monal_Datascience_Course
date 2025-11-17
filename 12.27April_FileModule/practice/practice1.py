class Home():
    def __init__(self,area,houses,builder):
        self.area =area
        self.houses =int(houses)
        self.builder=builder
    def get_house(self,customer_name):
        print(f"congrats{ customer_name} you have booked a home in {self.area} built by {self.builder}")
        self.houses -=1
        print(f"Total houses left is : {self.houses}")


builder1 = Home("Konankunte","100","Prestige")
builder2 = Home("Jp Nagar","25","Brigade")

builder1.get_house("Ande")
builder1.get_house("CG")
builder2.get_house("Pavan")