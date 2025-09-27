num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
operation = input("Enter what operation you want to do: ")
add = num1 + num2 
sub = num1 - num2
multiply = num1 * num2
divide = num1 / num2
if operation == "+":
    result = num1 + num2
    print(f"The sum is: {result}")
elif operation == "-":
    result = num1 - num2
    print(f"The difference is: {result}")
elif operation == "*":
    result = num1 * num2
    print(f"The product is: {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The quotient is: {result}")
    else:
        print("Error: Cannot divide by zero!")
else:
    print("Invalid operation. Please choose from 'add', 'sub', 'multiply', or 'divide'.")
