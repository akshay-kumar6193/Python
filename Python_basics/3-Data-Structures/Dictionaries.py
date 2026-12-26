empty_dist= {}
empty_dict = dict()
student = {'name': 'John', 'age': 25, 'city': 'New York'}
print(student)
# Accessing values in a dictionary 
print(student['name'])
print(student.get('age'))

# Default value if key doesn't exist
print(student.get('country', 'USA'))
print(student) # {'name': 'John', 'age': 25, 'city': 'New York'}

# Add or Modify key-value pairs
student['age'] = 26  # Modify existing key
student['country'] = 'USA'  # Add new key-value pair
print(student) # {'name': 'John', 'age': 26, 'city': 'New York', 'country': 'USA'}
# Delete key-value pairs
del student['country']
print(student) # {'name': 'John', 'age': 26, 'city': 'New York'}
student.pop('age')
print(student) # {'name': 'John', 'city': 'New York'}

## Dict functions
keys = student.keys()
values = student.values()
items = student.items()
print(items) # dict_items([('name', 'John'), ('city', 'New York')])
student['age'] = 26

# Copy by reference(warning: both variables point to the same dictionary)
student_copy = student
# Shallow Copy: Copy by value(will create a new dictionary with the same key-value pairs)
student_copy2 = student.copy()

#Loops

for(key, value) in student.items():
    print(f"{key}: {value}")

for key in student.keys():
    print(f"{key}: {student[key]}")

# Nested Dictionaries
nested_dict = {"student1": {"name": "John", "age": 25}, "student2": {"name": "Alice", "age": 22}}

student1 = nested_dict["student1"]["name"]
print(student1) # John
# Dict comphrehension
squares = {x: x * x if x % 2 == 0 else x ** 3 for x in range(6)}
print(squares) # {0: 0, 1: 1, 2: 4, 3: 27, 4: 16, 5: 125}