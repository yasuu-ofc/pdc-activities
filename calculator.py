def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


while True:
    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operation (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input!")
        break

    if op == "+":
        result = add(num1, num2)
        print("Result:", result)
