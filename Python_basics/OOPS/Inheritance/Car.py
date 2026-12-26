class Car:
    ## Constructor to initialize the car object
    def __init__(self, make, model):
        self.make = make
        self.model = model
        print(f"Car object created: {self.make} {self.model}")

    ## Instance method to display car information
    def display_info(self):
        print(f"Car Make: {self.make}, Model: {self.model}")