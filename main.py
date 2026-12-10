# Variables
key_pressed = ""

# Get user input
def get_numbers():
    num1 = float(input("\nEnter the first number: "))
    num2 = float(input("\nEnter the second number: "))
    
    return num1, num2


# Validate continuation input
def ask_to_continue():
    while True:
        choice = input("\nWould you like to continue? (y/n): ").strip().lower()

        if choice in ("y", "n"):
            return choice

        print("Error: Please enter 'y' or 'n'.")


# Arithmetic functions
def add(num1, num2):
    return num1 + num2
        
        
def subtract(num1, num2):
    return num1 - num2
    

def multiply(num1, num2):
    return num1 * num2


def divide(num1, num2):
    return num1 / num2
    
# Menu with all the options
def display_menu():
    print("=============================")
    print("      Python Calculator")
    print("=============================")
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("0. Exit")

#Main program
while key_pressed.strip().lower() != 'n': 
    display_menu()
    
    try:        
        operation_choice = int(input("\nSelect an operation: "))
        
        if operation_choice == 0:
            break

        elif operation_choice not in (1, 2, 3, 4):
            print("Error: Invalid option.\n")
            continue
        
        num1, num2 = get_numbers()
        
        match operation_choice:
            case 1:
                result = add(num1, num2)
            case 2:
                result = subtract(num1, num2)
            case 3:
                result = multiply(num1, num2)
            case 4:       
                result = divide(num1, num2)
        
        print("Result:", result)
        
        key_pressed = ask_to_continue()
        
    except ValueError:
        print("Error: Please enter a valid number.\n")
        input("Press a key to continue...")
        
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        input("Press a key to continue...")
        
print("\nBye!")
    
    


