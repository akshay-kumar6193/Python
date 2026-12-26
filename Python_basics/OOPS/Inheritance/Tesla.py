from Car import Car


class Tesla(Car):
    ## Constructor to initialize the Tesla object
    def __init__(self, make, model, battery_capacity):
        super().__init__(make, model)  # Call the constructor of the parent class (Car)
        self.battery_capacity = battery_capacity

    ## Instance method to display Tesla information
    def display_info(self):
        super().display_info()  # Call the display_info method of the parent class (Car)
        print(f"Battery Capacity: for {self.make} is {self.battery_capacity} kWh")