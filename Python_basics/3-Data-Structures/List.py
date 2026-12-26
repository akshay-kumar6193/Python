## Hetrogeneous data structure that can hold different types of data in a single list.
list1 = [1, "hello", 3.14, True]
print(f"First Element: {list1[0]}")

print(f"First to third: {list1[0:3]}")
 # Accessing the first element of the list

print(f"Last Element: {list1[-1:]}")
for i in list1:
    print("Iteration:", i)

print(f"Length of the list: {len(list1)}")

list1.append('Apple')
print(f"List after appending: {list1}")


list1.insert(5,'Banana')
print(f"List after inserting: {list1}")
## Remove first occurrence of the element from the list
list1.remove('Banana')
print(f"List after removing: {list1}")

## only for homogeneous data structure that can hold same types of data in a single list.
list2 = [5, 2, 9, 1, 5, 6]
list2.sort()
print(f"List after sorting: {list2}")

## Slicing the list to get a sublist
list3 = [1,2,3,4,5,6,7,8,9]
print(list3[1:3])
print(list3[:3])
print(list3[3:])
print(list3[::2])
print(list3[::-1])
print(list3[::-2])

# Answers:
# [2, 3]
# [1, 2, 3]
# [4, 5, 6, 7, 8, 9]
# [1, 3, 5, 7, 9]
# [9, 8, 7, 6, 5, 4, 3, 2, 1]
# [9, 7, 5, 3, 1]

for index, value in enumerate(list3):
    print(f"Index: {index}, Value: {value}")
# Index: 0, Value: 1
# Index: 1, Value: 2
# Index: 2, Value: 3
# ....

## List Comprehension

list4=[]
for i in range(0,10,2):
    list4.append(i**2)

# Expression: [operation/expression for item in iterable if condition]
## Can be converted to list comprehension as below
list5 = [i**2 for i in range(0,10,2)]

list6 = [i**2 for i in range(0,10,2) if i%4==0]

# Nested List Comprehension
list7 = [[(i,j) for j in range(1,4)] for i in range(5,8)]
# List comprehension with else condition
list8 = [i**2 if i % 2 == 0 else i**3 for i in range(10)]
print(f"List after list if/else comprehension: {list8}")
## List after list if/else comprehension: [0, 1, 4, 27, 16, 125, 36, 343, 64, 729]

