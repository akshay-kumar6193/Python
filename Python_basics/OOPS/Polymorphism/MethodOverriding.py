class Animal:
    def speak(self):
        return "Animal sound"
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Main:
    def main():
        animals = [Dog(), Cat()]

        for animal in animals:
            print(animal.speak())


if __name__ == "__main__":
    Main.main()