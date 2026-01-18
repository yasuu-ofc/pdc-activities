def add(a, b):
    return a + b

while True:
    print("Calculator - Add numbers")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input.2")
        break

    result = add(num1, num2)
    print("Result:", result)