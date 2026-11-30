# Money amount error handling

# Block 1: Input conversion
try:
    amount = float(input("Enter your amount: "))
except ValueError:
    print("Invalid number!") 
else:
# Block 2: Rules
    try:
        if amount <= 0:
            raise ValueError("Amount must be positive!")
    except ValueError as e:
        print(e)