class car:
    pass


audi = car()
bmw = car()

print(audi)  # <__main__.car object at 0x000001C56D3786E0>

class car:
    ## Constructor to initialize the car object
    def __init__(self, make, model):
        self.make = make
        self.model = model
    ## Instance method to display car information
    def display_info(self):
        print(f"Car Make: {self.make}, Model: {self.model}")

bmw = car("BMW", "X5")
bmw.display_info()