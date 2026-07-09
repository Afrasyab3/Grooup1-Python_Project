def main():
    try:
        x = int(input("Input first number: "))
        y = int(input("Enter second number: "))
    except ValueError:
        print("Error: Invalid number input. Please enter integers.")
        return

    operation = input("Choose your operation (+, -, *, /, //, %): ").strip()
    result = None

    if operation == '+':
        result = x + y
    elif operation == '-':
        result = x - y
    elif operation == '*':
        result = x * y
    elif operation == '/':
        if y == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = x / y
    elif operation == '//':
        if y == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = x // y   
    elif operation == '%':
        if y == 0:
            print("Error: Division by zero is not allowed.")
            return
        # Original code calculated percentage (x / y * 100)
        result = (x / y) * 100
    else:
        print("Error: Not a valid operation.")
        return
        
    print(f"The result of your operation is: {result}")

if __name__ == "__main__":
    main()
