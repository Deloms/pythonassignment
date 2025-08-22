# calculator.py
# Basic Calculator Program

# Get first number
first = float(input("Enter first number: "))

# Get the operation
op = input("Enter operation (+, -, *, /): ")

# Get second number
second = float(input("Enter second number: "))

# Check what to do
if op == "+":
    ans = first + second
    print(f"{first} + {second} = {ans}")

elif op == "-":
    ans = first - second
    print(f"{first} - {second} = {ans}")

elif op == "*":
    ans = first * second
    print(f"{first} * {second} = {ans}")

elif op == "/":
    if second != 0:
        ans = first / second
        print(f"{first} / {second} = {ans}")
    else:
        print("Can't divide by zero!")

else:
    print("Invalid operation entered.")
