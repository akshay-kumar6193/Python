## Function copy
## Closure
## Decorators

def welcome():
    print("Welcome to the jungle")

# Functin copy
wel = welcome
wel() # Print : Welcome to the jungle
del welcome
wel() # Print : Welcome to the jungle
# welcome() # Function not found

# Closures functions

def main_welcome():
    msg = "Welcome to main"
    def sub_welcome():
        print(msg)
        print("Welcome to Sub welcome")
    return sub_welcome()

main_welcome()
# Welcome to main
# Welcome to Sub welcome


def stringManu(func):
    s = "My name is Akshay"
    def manupulate():
        func()
    return manupulate


@stringManu
def printMyName():
    print(len('My Name'))

def repeat(n):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for _ in range(n):
                func(*args,**kwargs)
        return wrapper
    return decorator

@repeat(3)
def printHello():
    print(len("Hello"))

def main():
    printMyName()

if __name__ == "__main__":
    main()


