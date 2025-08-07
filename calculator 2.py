# Simple Calculator Program
# Ask user for two numbers
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))
#Ask the user for the operation
operation = input("Enter an operation (+ or -): ").strip()
#Perform the operation and display the result

if operation == "+":
     result = num1 + num2
     print(f"{num1} + {num2} = {result}")
if operation == "-":
   result = num1 - num2
   print(f"{num1} - {num2} = {result}")
