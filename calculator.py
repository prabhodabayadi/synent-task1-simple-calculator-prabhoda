import sys

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

# Map choices to their respective functions and symbols
OPERATIONS = {
    "1": {"func": add, "symbol": "+"},
    "2": {"func": subtract, "symbol": "-"},
    "3": {"func": multiply, "symbol": "*"},
    "4": {"func": divide, "symbol": "/"},
}

def get_number(prompt: str) -> float:
    """Repeatedly prompts user for a valid number, handling invalid inputs."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    print(" CLI Calculator ")
    
    while True:
        print("\nAvailable Operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        
        choice = input("\nSelect an operation (1-5): ").strip()
        
        if choice == "5":
            print("Goodbye!")
            sys.exit(0)
            
        if choice not in OPERATIONS:
            print("❌ Invalid choice. Please select a number between 1 and 5.")
            continue
            
        # Get inputs with built-in validation
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        
        # Execute operation and handle runtime math errors safely
        operation = OPERATIONS[choice]
        try:
            result = operation["func"](num1, num2)
            # Format output to look clean (e.g., 5.0 becomes 5, but 5.5 stays 5.5)
            formatted_result = f"{result:g}"
            formatted_num1 = f"{num1:g}"
            formatted_num2 = f"{num2:g}"
            
            print(f"\n✅ Result: {formatted_num1} {operation['symbol']} {formatted_num2} = {formatted_result}")
            
        except ZeroDivisionError as e:
            print(f"❌ Math Error: {e}")
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Graceful exit on Ctrl+C
        print("\nProgram interrupted by user. Exiting...")
        sys.exit(0)