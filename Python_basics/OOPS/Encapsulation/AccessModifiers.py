class Person:
    def __init__(self, name, age,gender,alive=True):
        self.__name = name ## private variable
        self.__age = age   ## private variable
        self.gender = gender ## public variable
        self._alive = alive ## protected variable

    def display_info(self):
        print(f"Name: {self.__name}, Age: {self.__age}, Gender: {self.gender}")


class Main:
    def main():
        person = Person("Alice", 30,"Female")
        person.display_info()
        print(person.gender)  # Accessing public variable
        # print(person.__name)  # This will raise an AttributeError because __name is private
        # print(person.__age)   # This will raise an AttributeError because __age is private

if __name__ == "__main__":
    Main.main()