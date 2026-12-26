class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog:
    def __init__(self, owner):
        self.owner = owner

    def bark(self):
        return f"Woof! to {self.owner}"


class DogAnimal(Animal, Dog):
    def __init__(self, name, owner):
        Animal.__init__(self, name)
        Dog.__init__(self, owner)    

    def speaks(self):
        print(super().speak())  # Call the speak method of the Animal class
        print(super().bark())  # Call the bark method of the Dog class
        return f"{self.name} says {self.bark()}"


class Main:
    def main():
        dog_animal = DogAnimal("Buddy", "Alice")
        print(dog_animal.speaks())   

if __name__ == "__main__":
    Main.main() 