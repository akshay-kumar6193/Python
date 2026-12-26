# List of Dunder Methods also Magic methods in Python
# Overriding Dunder Methods in Python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

    def __repr__(self):
        return f"Person(name={self.name!r}, age={self.age!r})"

# example of overriding comparison operators
# other keyword arguments are also used in dunder methods like __add__, __sub__, __mul__, __truediv__, etc.:
# Use of other keyword arguments in dunder methods is to allow for more flexibility and customization when defining the behavior of objects in Python.
#  By accepting additional keyword arguments, you can provide more context or options 
# for how the method should operate, making your classes more versatile and adaptable to different use cases.
# Basically,other Person object is passed to the dunder method as an argument, allowing you to compare or operate on two Person objects.
    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False

    def __lt__(self, other):
        if isinstance(other, Person):
            return self.age < other.age
        return NotImplemented

    def __hash__(self):
        return hash((self.name, self.age))


Person1 = Person("Alice", 30)
Person2 = Person("Bob", 25)

print(Person1==Person2)  # Output: False
print(Person1<Person2)   # Output: False