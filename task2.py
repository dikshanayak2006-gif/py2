def calculate(a, b, op):
    if op == "add":
        return a + b
    elif op == "sub":
        return a - b
    elif op == "mul":
        return a * b
    elif op == "div":
        return a / b if b != 0 else "Error: Zero Division"
    else:
        return "Invalid Operation"

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
operation = input("Enter operation (add/sub/mul/div): ")

result = calculate(x, y, operation)
print("Result:", result)