try:
    a=b
except NameError as e:
    print(f"NameError occurred: {e}")
except Exception as e:
    print(f"An error occurred: {e}")

# Try,except,else and finally block

try:
    result = 10 / 2
    print(f"Result of division: {result}")
except ZeroDivisionError as e:
    print(f"ZeroDivisionError occurred: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print(f"Result is: {result}")
finally:
    print("Execution completed.")