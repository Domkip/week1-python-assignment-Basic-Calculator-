# Asking the user to input two numbers and a math operation
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Choose an operation (+, -, *, /): ")

# Performing the operation and display the result
   #1 addition operation
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

    #subtraction operation
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
    #multiplication operation
elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
    #division opefration
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation! Please choose from +, -, *, or /.")
