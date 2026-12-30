
# Menu-Driven Calculator and Unit Converter

# Function for addition
def addition(a, b):
    return a + b

# Function for subtraction
def subtraction(a, b):
    return a - b

# Function for multiplication
def multiplication(a, b):
    return a * b

# Function for division
def division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Function for km to miles
def km_to_miles(km):
    return km * 0.621371

# Function for Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


# Main program
while True:

    print("\n===== MAIN MENU =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Kilometers to Miles")
    print("6. Celsius to Fahrenheit")
    print("7. Quit")

    choice = input("Enter your choice (1-7): ")

    if choice in ["1", "2", "3", "4"]:

        while True:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                break
            except ValueError:
                print("Invalid input! Enter numbers only.")

        if choice == "1":
            print("Result:", addition(num1, num2))

        elif choice == "2":
            print("Result:", subtraction(num1, num2))

        elif choice == "3":
            print("Result:", multiplication(num1, num2))

        elif choice == "4":
            print("Result:", division(num1, num2))

    elif choice == "5":
        try:
            km = float(input("Enter kilometers: "))
            print("Miles:", km_to_miles(km))
        except ValueError:
            print("Invalid input! Enter a number.")

    elif choice == "6":
        try:
            c = float(input("Enter Celsius: "))
            print("Fahrenheit:", celsius_to_fahrenheit(c))
        except ValueError:
            print("Invalid input! Enter a number.")

    elif choice == "7":
        print("Thank you! Program ended.")
        break

    else:
        print("Invalid choice! Please select 1 to 7.")
