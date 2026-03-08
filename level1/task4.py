def add(x, y):
    """Add two numbers"""
    return x + y


def subtract(x, y):
    """Subtract two numbers"""
    return x - y


def multiply(x, y):
    """Multiply two numbers"""
    return x * y


def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Division by zero"
    return x / y


def modulo(x, y):
    """Get modulo of two numbers"""
    if y == 0:
        return "Error: Modulo by zero"
    return x % y


def main():
    print("Basic Calculator Program")
    print("-" * 40)

    # Get first number
    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # Get second number
    while True:
        try:
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # Get operator
    print("\nAvailable operators:")
    print("  + : Addition")
    print("  - : Subtraction")
    print("  * : Multiplication")
    print("  / : Division")
    print("  % : Modulo")

    while True:
        operator = input("\nEnter operator (+, -, *, /, %): ").strip()
        if operator in ['+', '-', '*', '/', '%']:
            break
        else:
            print("Invalid operator. Please enter one of: +, -, *, /, %")

    # Perform calculation
    if operator == '+':
        result = add(num1, num2)
    elif operator == '-':
        result = subtract(num1, num2)
    elif operator == '*':
        result = multiply(num1, num2)
    elif operator == '/':
        result = divide(num1, num2)
    elif operator == '%':
        result = modulo(num1, num2)

    # Display result
    print("\n" + "-" * 40)
    print(f"Result: {num1} {operator} {num2} = {result}")


if __name__ == "__main__":
    main()
