## Polymorphism with Abstract base classes in Python.

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

class Motorcycle(Vehicle):
    def start_engine(self):
        print("Motorcycle engine started.")

class Main:
    def main():
        vehicles = [Car(), Motorcycle()]

        for vehicle in vehicles:
            vehicle.start_engine()

if __name__ == "__main__":
    Main.main()