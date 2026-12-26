def print_student(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


students={
    'student1': 'John',
    'student2': 'Jane'
}
child = {'child1': 'Alice', 'child2': 'Bob'}
print_student(**students,**child)