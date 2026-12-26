list1 = [1,2,3,4,5,6]
iterator = iter(list1)
print(next(iterator))

# Generator - A lazy operation where yield stores values
def square(n):
    for i in range(0,n+1):
        yield i**2

a = square(5)

print(next(a))
print(next(a))
print(next(a))

## Generators are basically used for reading large files because
# they allow to read files one line at a time

