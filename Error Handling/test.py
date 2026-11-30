# Division error handling
try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("Not a number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(f"Result is {result}") # only runs if no error
finally:
    print("Execution finished.") # always runs