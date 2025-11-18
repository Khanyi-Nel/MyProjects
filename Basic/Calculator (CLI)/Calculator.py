def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        return "Error: Cannot divide by zero"
    return n1 / n2

def calculator():
    print("Simple Terminal Calculator")
    print("Operations: +, -, *, /")
    print("Enter 'quit' to exit")

    while True:
        try:
            # Get user input for the operation
            operation = input("Enter operation (+, -, *, /): ")
            if operation.lower() == 'quit':
                break
            if operation not in ['+', '-', '*', '/']:
                print("Invalid operation. Please enter +, -, *, or /")
                continue

            # Get user input for numbers
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = None
            if operation == '+':
                result = add(num1, num2)
            elif operation == '-':
                result = subtract(num1, num2)
            elif operation == '*':
                result = multiply(num1, num2)
            elif operation == '/':
                result = divide(num1, num2)

            print(f"Result: {result}\n")

        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")
