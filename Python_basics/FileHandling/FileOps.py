
# Read afile
with open('example.txt','r') as file:
    content = file.read()
    for line in content.split('\n'):
        print(line)

# Write a file
with open('example.txt','w') as file:
    file.write('Hello, World!')
    file.write('\nThis is a test file.')
# Write to a file in append mode or use 'w+'
with open('example.txt','a') as file:
    file.write('\nAppending a new line to the file.')

# To read in write/Read in byte mode 'wb' or 'rb'    

# Handle curson by using seek() and tell()