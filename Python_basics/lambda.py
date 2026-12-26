def addition(a, b):
    return a + b

# Converted to lambda
# function_name = lambda parameters: expression
addition2 = lambda a,b:a+b

print("Added element: ",addition2(3,4))

even =lambda a:a%2==0

print("Is number even: ",even(4))

## All are lazy evaluation functions, they will only be executed when called.
#### MAP Function ---------------


list1 = list(map(lambda x:x**2, list(range(1,10,2))))
print("Square of numbers: ",list1)

## Multiple Iterables can be passed to map function, the function will take one element from each iterable and pass it to the function.
list2 = list(map(lambda x,y:x+y, list(range(1,10,2)), list(range(10,20,2))))
print("Sum of two lists: ",list2)


fruits= ['apple', 'banana', 'cherry']

upper_fruits = list(map(str.upper, fruits))
print("Uppercase fruits: ",upper_fruits)

people=[{'name': 'John', 'age': 25},{'name': 'Alice', 'age': 26}]

names = list(map(lambda person: person['name'],people))
print("Names of people: ",names)

## Filter Function ---------------
def is_even(num):
    return num%2==0

even_num = list(filter(is_even, list(range(1,10))))
print("Even numbers: ",even_num)